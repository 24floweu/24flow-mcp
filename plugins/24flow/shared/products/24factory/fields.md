# Key objects and fields

Only fields agents usually need. Every API name has the `sfy24__` prefix unless it is a standard field (`Name`, `Id`, `CreatedDate`, `LastModifiedDate`). `→` = lookup/master-detail target; "rel" = relationship name for dot paths; "child" = child relationship name for subqueries. For other fields describe the object in the org with the connector's schema tool (e.g. `getObjectSchema`).

## sfy24__ProductionOrder__c (Production Order)

| Field | Type | Meaning |
|---|---|---|
| `Name` | Text | PO number shown to users |
| `sfy24__ProductionOrder_Status__c` | Picklist | `Scheduled`, `Released`, `In_Progress` (label In Progress), `Done` |
| `sfy24__IsReleased__c`, `sfy24__IsFinished__c` | Checkbox | released to floor; all operations finished |
| `sfy24__Delivery_Date__c` | Date | customer delivery date; lateness basis |
| `sfy24__Planned_Start__c`, `sfy24__Planned_End__c` | Date | internal plan (`...DateTime__c` variants exist) |
| `sfy24__Order_Date__c`, `sfy24__Released_Date__c` | Date | order and release date |
| `sfy24__Quantity__c` | Number | quantity to produce |
| `sfy24__Priority__c`, `sfy24__Sequence__c` | Number | priority and order |
| `sfy24__Account__c` → Account (rel `sfy24__Account__r`) | Lookup | customer |
| `sfy24__Product__c` → Product2 (rel `sfy24__Product__r`) | Lookup | product to make |
| `sfy24__Parent_ProductionOrder__c` → PO (rel `sfy24__Parent_ProductionOrder__r`, child `sfy24__ProductionOrders__r`) | Lookup | parent of a sub-order |
| `sfy24__Predecessor__c` → PO | Lookup | must finish first |
| `sfy24__Project_Manager__c` → Employee (rel `sfy24__Project_Manager__r`) | Lookup | responsible |
| `sfy24__WIP_Control_System_PO__c` | Picklist | `KANBAN`, `CONWIP`, `POLCA`, `POLCA Time` |
| `sfy24__Capacity_Problem__c` | Checkbox | flagged by planning |
| `sfy24__Sales_Order__c`, `sfy24__Purchase_Order__c` | Text | customer references |
| Children | | `sfy24__Operations__r`, `sfy24__Operation_Routing__r`, `sfy24__Operation_Products__r`, `sfy24__Time_Entries__r`, `sfy24__Incidents__r` |

## sfy24__Operation__c (Operation)

| Field | Type | Meaning |
|---|---|---|
| `Name` | AutoNumber | not meaningful: show `sfy24__Subject__c` |
| `sfy24__Subject__c` | Text | operation title |
| `sfy24__Production_Order__c` → PO (rel `sfy24__Production_Order__r`) | Lookup | parent order |
| `sfy24__Team__c` → Team (rel `sfy24__Team__r`) | Lookup | team that does the work |
| `sfy24__Operation_Routing__c` → Operation Routing (rel `sfy24__Operation_Routing__r`) | Lookup | hand-over package it belongs to |
| `sfy24__Operation_Type__c` → Operation Type | Lookup | type, default estimates |
| `sfy24__Predecessor__c` → Operation | Lookup | previous operation |
| `sfy24__Status__c` | Picklist | `New`, `In Progress`, `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled` |
| `sfy24__Status_Category__c` | Picklist | `New`, `InProgress`, `OnHold`, `Completed`, `Closed`, `None`, `CannotComplete`, `Canceled` (no spaces) |
| `sfy24__Is_Released__c`, `sfy24__Is_Finished__c`, `sfy24__Is_Closed__c` | Checkbox | finished = production work done (authoritative) |
| `sfy24__Sequence__c` | Number | sort order within the PO |
| `sfy24__Start_Date__c`, `sfy24__End_Date__c` | DateTime | planned start/end |
| `sfy24__Estimated_Duration__c`, `sfy24__Duration__c` | Number | estimate / effective duration, unit in `sfy24__Duration_Type__c` (`Hours`, `Minutes`) |
| `sfy24__Quantity_Required__c` | Formula | from the PO quantity |
| `sfy24__Quantity_Completed__c`, `sfy24__Percentage_completion__c` | Number/Percent | progress, set from time registration |
| `sfy24__Delivery_Date__c` | Formula | PO delivery date |
| `sfy24__TouchTimeQrmMinutes__c`, `sfy24__NonTouchTimeQrmMinutes__c` | Formula | QRM touch/non-touch minutes |
| Children | | `sfy24__Time_Entries__r`, `sfy24__Operation_Employees__r`, `sfy24__Operation_Products__r`, `sfy24__OperationScraps__r`, `sfy24__EquipmentAssignments__r`, `sfy24__OperationIncidents__r` |

## sfy24__Operation_Routing__c (Operation Routing)

| Field | Type | Meaning |
|---|---|---|
| `Name` | Text | technical; use PO + team names |
| `sfy24__ProductionOrder__c` → PO (rel `sfy24__ProductionOrder__r`) | MasterDetail | order |
| `sfy24__From__c` → Team (rel `sfy24__From__r`) | Lookup | team doing the work; the team whose buffer/WIP this is |
| `sfy24__To__c` → Team (rel `sfy24__To__r`) | Lookup | next team that may claim the hand-over |
| `sfy24__Status__c` | Picklist | `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE` |
| `sfy24__Sequence__c` | Number | order of routings in the PO |
| `sfy24__Predecessor__c` → Operation Routing | Lookup | previous routing |
| `sfy24__POLCA_Paired_Cell__c` → Paired Cell (rel `sfy24__POLCA_Paired_Cell__r`) | Lookup | loop providing cards/time |
| `sfy24__Polca_Cards_Required__c`, `sfy24__Time_Required_From_To_Min__c` | Number | cards / minutes taken from the loop |
| `sfy24__canClaimCapacity__c`, `sfy24__canReleaseCapacity__c` | Formula checkbox | can be claimed / released now |
| `sfy24__isWorkFromTeamReleased__c`, `sfy24__isWorkFromTeamFinished__c` | Checkbox | work of From team released / finished |
| `sfy24__Team_Name_From__c`, `sfy24__Team_Name_To__c` | Formula text | team names without a join |
| Child | | `sfy24__Operations__r` (operations of the package) |

## sfy24__POLCA_Paired_Cell__c (Paired Team)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__From__c`, `sfy24__To__c` → Team | Lookup / MasterDetail | loop between two teams |
| `sfy24__NumberCards__c`, `sfy24__Claimed_Cards__c`, `sfy24__AvailableCards__c` | Number / formula | card budget, in use, free |
| `sfy24__Time_representing_minutes__c`, `sfy24__Claimed_Time__c`, `sfy24__AvailableTime__c` | Number / formula | time budget in minutes |
| `sfy24__Status__c` | Picklist | `Free`, `Used` |

## sfy24__Team__c (Team)

| Field | Type | Meaning |
|---|---|---|
| `Name` | Text | team name (Team Name) |
| `sfy24__Category__c` | Picklist | `Cell`, `Cluster`, `Resource` |
| `sfy24__Parent_Team__c` → Team (rel `sfy24__Parent_Team__r`, child `sfy24__ChildTeams__r`) | Lookup | hierarchy |
| `sfy24__Team_Lead__c` → Employee (rel `sfy24__Team_Lead__r`) | Lookup | lead |
| `sfy24__CapacityRenewableDaily__c` | Number | minutes available per day |
| `sfy24__DeveloperName__c`, `sfy24__External_Id__c` | Text | stable keys |
| `sfy24__isBookable__c` | Checkbox | can be booked on |
| Children | | `sfy24__EmployeesTeams__r`, `sfy24__Operations__r`, `sfy24__Operation_Routing_From__r`, `sfy24__Operation_Routing_To__r`, `sfy24__TeamSkills__r`, `sfy24__TeamEquipments__r` |

## sfy24__Employee__c (Employee)

| Field | Type | Meaning |
|---|---|---|
| `Name` | Text | display name |
| `sfy24__Firstname__c`, `sfy24__Lastname__c`, `sfy24__Email__c` | Text | person |
| `sfy24__User__c` → User (rel `sfy24__User__r`) | Lookup | Salesforce user: links "me" to an employee |
| `sfy24__Manager__c` → Employee (rel `sfy24__Manager__r`) | Lookup | manager |
| `sfy24__CapacityRenewableDaily__c` | Number | minutes available per day; often empty |
| `sfy24__WorkscheduleMondayMin__c` … `sfy24__WorkscheduleSundayMin__c` | Number | scheduled minutes per weekday (7 fields: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday) |
| `sfy24__CanStartParallelTimeEntries__c` | Checkbox | may run several time entries at once |
| Note | | no team field: use `sfy24__EmployeeTeam__c` |
| Children | | `sfy24__Time_Entries__r`, `sfy24__EmployeesTeams__r`, `sfy24__Time_Off__r` (older versions), `sfy24__Employee_Skill_Assignments__r`, `sfy24__Employee_Trainings__r`, `sfy24__Operation_Employees__r` |

## sfy24__EmployeeTeam__c (Employee Team)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Employee__c` → Employee (rel `sfy24__Employee__r`) | MasterDetail | member |
| `sfy24__Team__c` → Team (rel `sfy24__Team__r`) | MasterDetail | team |
| `sfy24__CapacityRenewableDaily__c` | Number | minutes per day the employee gives this team |

## sfy24__Operation_Employee__c (planned assignment)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Employee__c` → Employee, `sfy24__Operation__c` → Operation, `sfy24__Team__c` → Team | Lookup | who is planned on what, for which team |
| `sfy24__Planned_Start_Date__c`, `sfy24__Planned_End_Date__c` | DateTime | planned window |

## sfy24__Time_Entry__c (Time Entry = time registration)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Employee__c` → Employee (rel `sfy24__Employee__r`) | Lookup | who |
| `sfy24__Operation__c` → Operation (rel `sfy24__Operation__r`) | Lookup | may be null |
| `sfy24__ProductionOrder__c` → PO (rel `sfy24__ProductionOrder__r`) | Lookup | may be null; use the operation's PO as fallback |
| `sfy24__Time_Activity__c` → Time Activity (rel `sfy24__Time_Activity__r`) | Lookup | required |
| `sfy24__Start__c`, `sfy24__Stop__c` | DateTime | clock in/out; `Stop` null = running |
| `sfy24__DurationMinutes__c`, `sfy24__Duration_Hours__c` | Formula | `(Stop - Start)` x 1440 / x 24; blank Stop counts as 0 so running entries are hugely negative: filter `Stop__c != NULL` |
| `sfy24__Quantity_Completed__c` | Number | quantity registered at stop |
| `sfy24__Percentage_completion__c` | Percent | progress registered at stop |
| `sfy24__Confirm__c` | Checkbox | "Completed": operation finished at this stop |
| `sfy24__Comment__c` | TextArea | comment (required by some activities) |
| `sfy24__QuantityRequired__c` | Formula | operation's required quantity |
| Note | | no team and no date field: team via operation or `sfy24__EmployeeTeam__c`; period on `sfy24__Start__c` |

## sfy24__Time_Activity__c (Time Activity)

| Field | Type | Meaning |
|---|---|---|
| `Name` | Text | activity name |
| `sfy24__Activity_Code__c` | Text | grouping code |
| `sfy24__isActive__c` | Checkbox | selectable |
| `sfy24__StopType__c` | Picklist | `Confirm Quantity`, `Confirm Flag`, `Percentage of completion` |
| `sfy24__Update_Operation_Status__c` | Checkbox | stop may mark the operation finished |

## sfy24__Time_Off__c (Employee Time Off)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Employee__c` → Employee | MasterDetail | whose |
| `sfy24__Date__c` | Date | day |
| `sfy24__Start_Date__c`, `sfy24__End_Date__c` | DateTime | span |
| `sfy24__Duration_Minutes__c`, `sfy24__Scheduled_Minutes__c` | Number | minutes off / scheduled |
| `sfy24__Type__c`, `sfy24__Status__c` | Text | free text, not picklists |
| Note | | not present in every 24Flow version: describe it first; if it does not exist, absences come only from `sfy24__EmployeePlanning__c` |

## sfy24__Operation_Product__c (material line)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Production_Order__c` → PO, `sfy24__Operation__c` → Operation, `sfy24__Product__c` → Product2 | MD / Lookup | what is needed where |
| `sfy24__Quantity__c` | Number | required quantity |
| `sfy24__Status__c` | Picklist | `Draft`, `Assigned`, `On Order`, `In Stock`, `Picked`, `Confirmed`, `Problem` |
| `sfy24__Stock__c`, `sfy24__Stock_ok__c` | Formula | stock level; true if stock exceeds quantity |
| `sfy24__Stock_Type__c` | Picklist | `Floor`, `Grab`, `Kitting`, `Warehouse` |
| `sfy24__ProductAvailable__c` | DateTime | expected availability |

## Scrap and output

| Object.field | Type | Meaning |
|---|---|---|
| `sfy24__OperationScrap__c`: `sfy24__Operation__c`, `sfy24__Production_Order__c`, `sfy24__Quantity__c`, `sfy24__Reason__c` | | scrap record; reasons: `Communication errors`, `Improper setup`, `Manual processes`, `Operator error`, `Poor equipment maintenance`, `Poor tool maintenance`, `Poor tool quality`, `Training issues`; no business date (use `CreatedDate`) |
| `sfy24__Operation_Output_Trace__c`: `sfy24__Operation__c`, `sfy24__Employee__c`, `sfy24__Time_Entry__c`, `sfy24__Quantity_Completed__c`, `sfy24__Start__c`, `sfy24__Stop__c`, `sfy24__Type__c` | | written on stop with quantity; `Type__c` `Output`, `Scrap`, `Rework` |

## sfy24__Equipment__c, assignment and OEE

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Equipment__c`: `Name`, `sfy24__ANDON_Status__c`, `sfy24__Serial_Number__c` | | ANDON: `Green` Running, `Orange` Warning, `Red` Halted, `White` Completed, `Blue` Quality problem |
| `sfy24__Equipment_Assignment__c`: `sfy24__Equipment__c`, `sfy24__Operation__c`, `sfy24__Production_Order__c`, `sfy24__CycleCount__c` | | machine used on an operation |
| `sfy24__OEE__c`: `sfy24__EquipmentAssignment__c`, `sfy24__StartDate__c`, `sfy24__EndDate__c`, `sfy24__OEE__c`, `sfy24__Availability__c`, `sfy24__Performance__c`, `sfy24__Quality__c`, `sfy24__AvailableTime__c`, `sfy24__UnplannedStops__c`, `sfy24__PlannedStops__c`, `sfy24__GoodPartsCount__c`, `sfy24__TotalUnitsProduced__c` | | OEE record per assignment; KPIs are formulas; times in minutes |
| `sfy24__TeamEquipment__c`: `sfy24__Team__c`, `sfy24__Equipment__c`, `sfy24__Workschedule<Weekday>Min__c`, `sfy24__CapacityRenewableDaily__c` | | equipment of a team, with its schedule |

## sfy24__Incident__c (Incident)

| Field | Type | Meaning |
|---|---|---|
| `Name` | AutoNumber | IN-nnnnn |
| `sfy24__Subject__c`, `sfy24__Remarks__c` | Text / LongText | description |
| `sfy24__Status__c` | Picklist | `New`, `Ongoing`, `Escalated`, `Finished` |
| `sfy24__Equipment__c`, `sfy24__Operation__c`, `sfy24__ProductionOrder__c`, `sfy24__Account__c` | Lookup | context |
| `sfy24__FromTeam__c`, `sfy24__ToTeam__c` → Team | Lookup | team that raised the incident and team that must solve it (newer versions; describe first) |
| `sfy24__FromTeamName__c`, `sfy24__ToTeamName__c`, `sfy24__OperationSubject__c`, `sfy24__ProductionOrderName__c` | Formula | names for display |
| `CreatedDate` | DateTime | when it was raised; use it for periods |

**Team of an incident**, first that is filled: `FromTeam__c`; the team of its equipment (`Equipment__c IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')`); the operation's team (`Operation__r.sfy24__Team__c`). Most incidents are raised on equipment, so a filter on the operation's team alone often returns nothing. A semi-join cannot be combined with `OR`: run one query on `FromTeam__c`/`ToTeam__c` and one with the equipment semi-join, then merge by incident `Name`.

## Skills and training

| Object.field | Meaning |
|---|---|
| `sfy24__Employee_Skill__c`: `Name` | skill catalogue |
| `sfy24__Employee_Skill_Assignment__c`: `sfy24__Employee__c`, `sfy24__Skill__c` (rel `sfy24__Skill__r`), `sfy24__Skill_Level__c` (`Level 1`..`Level 4`) | employee has skill at level |
| `sfy24__TeamSkill__c`: `sfy24__Team__c`, `sfy24__EmployeeSkill__c` (rel `sfy24__EmployeeSkill__r`), `sfy24__SkillLevel__c` | skill and level a team requires |
| `sfy24__Training__c`: `Name`, `sfy24__Employee_Skill__c`, `sfy24__Start_Level__c` (`Level 0`..`Level 3`), `sfy24__New_Level__c` (`Level 1`..`Level 4`) | training offer, grants skill level |
| `sfy24__Employee_Training__c`: `sfy24__Employee__c`, `sfy24__Training__c`, `sfy24__Status__c` (`Open Request`, `To Start`, `Ongoing`, `Succeeded`, `Failed`, `Declined`), `sfy24__Date_of_Request__c`, `sfy24__Date_Started__c`, `sfy24__Date_Finished__c` | employee follows a training |

## Team Cockpit configuration (read-only)

| Object.field | Meaning |
|---|---|
| `sfy24__TeamviewerSetting__c`: `Name`, `sfy24__ViewType__c` (`OPERATION`, `OPERATION_ROUTING`), `sfy24__TeamReference__c` (default `sfy24__From__c`), `sfy24__Filter__c` (JSON), `sfy24__ShowWorkloadVisualisation__c`, `sfy24__ShowEmployeeColumn__c`, `sfy24__ShowProgressBar__c`, `sfy24__ShowOperationSummary__c` | cockpit page configuration; not linked to a team |
| `sfy24__TeamviewerSettingItem__c`: `sfy24__Status__c`, `sfy24__Weight__c`, `sfy24__VisibleLinesCount__c`; child `sfy24__Teamviewer_Setting_Items__r` | status columns shown, in weight order |
| `sfy24__TeamviewerSettingAction__c`: `sfy24__Label__c`, `sfy24__Status__c`, `sfy24__Flow_Name__c`, `sfy24__Order__c`; child `sfy24__Teamviewer_Setting_Actions__r` | action buttons per status |
| `sfy24__TeamviewerSettingFlow__c`: `sfy24__From_Status__c`, `sfy24__To_Status__c`, `sfy24__Reserve_Polca__c`, `sfy24__Release_Polca__c`; child `sfy24__Teamviewer_Setting_Flows__r` | allowed status transitions |
| `sfy24__TeamviewerSettingHighlightRule__c`: `sfy24__HighlightField__c`, `sfy24__ColorType__c`, `sfy24__ColorValue__c`, `sfy24__ApplyTo__c`, `sfy24__Priority__c`; child `sfy24__Teamviewer_Setting_Highlight_Rules__r` | row/cell colouring rules |

## Planning

| Object.field | Meaning |
|---|---|
| `sfy24__PlanningVersion__c`: `Name`, `sfy24__Status__c` (`Draft`, `Executing`, `Transferring`, `Transferred`, `Allocating`, `Allocated`, `Publishing`, `Published`, `Archived`, `Error`), `sfy24__BaselineDate__c`, `sfy24__PlanningWindowMonths__c`, `sfy24__Score__c`, `sfy24__ErrorMessage__c` | optimizer run |
| `sfy24__PlanningAllocationOperation__c`: `sfy24__Operation__c`, `sfy24__PlanningVersion__c`, `sfy24__PlannedStart__c`, `sfy24__PlannedStop__c` | planned window per operation |
| `sfy24__PlanningAllocationProductionOrder__c`: `sfy24__ProductionOrder__c`, `sfy24__PlanningVersion__c`, `sfy24__PlannedStart__c`, `sfy24__PlannedStop__c` | planned window per PO |
