# 24Factory domain model

Relationship map and key fields. All names carry the `sfy24__` prefix, omitted below for readability except in SOQL paths.

## Relationship map

```mermaid
erDiagram
    ProductionOrder ||--o{ Operation : "Production_Order__c"
    ProductionOrder ||--o{ ProductionOrder : "Parent_ProductionOrder__c"
    ProductionOrder ||--o{ Operation_Routing : "ProductionOrder__c (MD)"
    ProductionOrder ||--o{ Operation_Product : "Production_Order__c (MD)"
    ProductionOrder ||--o{ Incident : "ProductionOrder__c"
    Team ||--o{ Operation : "Team__c"
    Team ||--o{ Operation_Routing : "From__c / To__c"
    Team ||--o{ POLCA_Paired_Cell : "From__c / To__c (MD)"
    Team ||--o{ Team : "Parent_Team__c"
    Team ||--o{ EmployeeTeam : "Team__c (MD)"
    Employee ||--o{ EmployeeTeam : "Employee__c (MD)"
    Employee ||--o{ Time_Entry : "Employee__c"
    Employee ||--o{ Operation_Employee : "Employee__c"
    Employee ||--o{ Time_Off : "Employee__c (MD)"
    Employee ||--o{ Employee_Skill_Assignment : "Employee__c (MD)"
    Employee ||--o{ Employee_Training : "Employee__c"
    Operation_Routing ||--o{ Operation : "Operation__c.Operation_Routing__c"
    POLCA_Paired_Cell ||--o{ Operation_Routing : "POLCA_Paired_Cell__c"
    Operation ||--o{ Time_Entry : "Operation__c"
    Operation ||--o{ Operation_Employee : "Operation__c"
    Operation ||--o{ Operation_Product : "Operation__c"
    Operation ||--o{ OperationScrap : "Operation__c"
    Operation ||--o{ Operation_Output_Trace : "Operation__c (MD)"
    Operation ||--o{ Equipment_Assignment : "Operation__c"
    Operation ||--o{ Incident : "Operation__c"
    Operation ||--o| Operation : "Predecessor__c"
    Time_Activity ||--o{ Time_Entry : "Time_Activity__c (required)"
    Equipment ||--o{ Equipment_Assignment : "Equipment__c"
    Equipment_Assignment ||--o{ OEE : "EquipmentAssignment__c (MD)"
    Equipment ||--o{ Incident : "Equipment__c"
    Employee_Skill ||--o{ Employee_Skill_Assignment : "Skill__c"
    Employee_Skill ||--o{ TeamSkill : "EmployeeSkill__c"
    Employee_Skill ||--o{ Training : "Employee_Skill__c"
    Training ||--o{ Employee_Training : "Training__c"
```

## Cardinalities in words

- A PO has many operations, many routings, many material lines. A sub-PO points to its parent PO.
- An operation belongs to one PO and one team. It may point to one routing; a routing groups the operations of the From team for that PO (one routing per team hand-over, or one per operation when `GenOpRoutingPerOperation__c` is set).
- A routing has one From team and one To team. Routings of a PO are chained by `Predecessor__c` (the routing that must finish first).
- A paired cell is a unique From/To team loop and holds the card/time budget. Many routings (across POs) share one paired cell.
- An employee has zero to many teams (`EmployeeTeam__c`), many time entries, many planned assignments (`Operation_Employee__c`).
- A time entry has exactly one activity, at most one employee, at most one operation, at most one PO.

## Key fields per entity

| Entity | Fields to select by default |
|---|---|
| `sfy24__ProductionOrder__c` | `Name`, `sfy24__ProductionOrder_Status__c`, `sfy24__Delivery_Date__c`, `sfy24__Planned_Start__c`, `sfy24__Planned_End__c`, `sfy24__Quantity__c`, `sfy24__Priority__c`, `sfy24__IsReleased__c`, `sfy24__IsFinished__c`, `sfy24__Released_Date__c`, `sfy24__Account__r.Name`, `sfy24__Product__r.Name`, `sfy24__Capacity_Problem__c`, `sfy24__WIP_Control_System_PO__c` |
| `sfy24__Operation__c` | `sfy24__Subject__c`, `sfy24__Status__c`, `sfy24__Is_Finished__c`, `sfy24__Team__r.Name`, `sfy24__Production_Order__r.Name`, `sfy24__Sequence__c`, `sfy24__Start_Date__c`, `sfy24__End_Date__c`, `sfy24__Estimated_Duration__c`, `sfy24__Duration_Type__c`, `sfy24__Quantity_Required__c`, `sfy24__Quantity_Completed__c`, `sfy24__Percentage_completion__c` |
| `sfy24__Operation_Routing__c` | `Name`, `sfy24__Status__c`, `sfy24__From__r.Name`, `sfy24__To__r.Name`, `sfy24__ProductionOrder__r.Name`, `sfy24__Sequence__c`, `sfy24__Polca_Cards_Required__c`, `sfy24__Time_Required_From_To_Min__c`, `sfy24__canClaimCapacity__c` |
| `sfy24__Team__c` | `Name`, `sfy24__Category__c`, `sfy24__Parent_Team__r.Name`, `sfy24__Team_Lead__r.Name`, `sfy24__CapacityRenewableDaily__c` |
| `sfy24__Employee__c` | `Name`, `sfy24__Email__c`, `sfy24__User__c`, `sfy24__Manager__r.Name`, `sfy24__CapacityRenewableDaily__c`, `sfy24__CanStartParallelTimeEntries__c` |
| `sfy24__Time_Entry__c` | `sfy24__Employee__r.Name`, `sfy24__Operation__r.sfy24__Subject__c`, `sfy24__ProductionOrder__r.Name`, `sfy24__Time_Activity__r.Name`, `sfy24__Start__c`, `sfy24__Stop__c`, `sfy24__DurationMinutes__c`, `sfy24__Duration_Hours__c`, `sfy24__Quantity_Completed__c`, `sfy24__Confirm__c`, `sfy24__Comment__c` |
| `sfy24__Time_Activity__c` | `Name`, `sfy24__Activity_Code__c`, `sfy24__isActive__c`, `sfy24__StopType__c` |
| `sfy24__POLCA_Paired_Cell__c` | `Name`, `sfy24__From__r.Name`, `sfy24__To__r.Name`, `sfy24__NumberCards__c`, `sfy24__Claimed_Cards__c`, `sfy24__AvailableCards__c`, `sfy24__AvailableTime__c`, `sfy24__Status__c` |

## Time entry: how the team is derived

There is no team field on `sfy24__Time_Entry__c`. Use one of two definitions and say which one you used when it matters:

1. **Work team (default).** The team the operation belongs to: `sfy24__Operation__r.sfy24__Team__c`. Answers "hours booked on Assembly operations". Includes people from other teams who helped; excludes entries without operation.
2. **Home team.** The team(s) the employee belongs to: `sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')`. Answers "hours of the people of Assembly". Includes entries without operation; an employee in two teams counts in both.

Clusters: when a team is a Cluster, its Cells are children (`Parent_Team__c`). Include children with `sfy24__Operation__r.sfy24__Team__r.sfy24__Parent_Team__c = '{teamId}'` (one level) alongside the team itself.

## Production order reaching from a time entry

`sfy24__ProductionOrder__c` on the entry may be empty even when the operation is set. Use `sfy24__Operation__r.sfy24__Production_Order__r.Name` for a reliable PO name, or filter with `(sfy24__ProductionOrder__r.Name = 'x' OR sfy24__Operation__r.sfy24__Production_Order__r.Name = 'x')`.

## Shop-floor flow (WIP control)

1. PO is released (`IsReleased__c`); its operations and routings are generated per production type.
2. First routing (no predecessor) becomes `INBUFFER` when all work of its From team is released. Later routings become `EXPECTED` when the predecessor goes `INPROCESS` and `INBUFFER` when the predecessor is `DONE`.
3. The From team claims the hand-over: cards/time are taken from the paired cell (`Claimed_Cards__c`, `Claimed_Time__c`), routing goes `INPROCESS`. Operators clock in on the operations with time entries.
4. When the From team's operations are finished the routing is `DONE` and the cards are released.
5. When all operations are finished the PO is `Done` (`IsFinished__c`).
