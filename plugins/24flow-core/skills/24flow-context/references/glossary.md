# Glossary: business term to objects and fields

All objects are `sfy24__<Name>__c` unless marked standard. Owner = plugin/skill family. Verified against the generated references.

## People and teams (24Factory; resolution in `24flow-identity`)

| Term | Object / field | Owner |
|---|---|---|
| employee, operator, worker, person | `sfy24__Employee__c` (Name, `sfy24__Firstname__c`, `sfy24__Lastname__c`, `sfy24__User__c`, `sfy24__Manager__c`) | factory |
| user (Salesforce login) | `User`; linked via `sfy24__Employee__c.sfy24__User__c` | factory |
| manager, direct reports | `sfy24__Employee__c.sfy24__Manager__c` | factory |
| team, cell, cluster, resource, work center | `sfy24__Team__c`; kind in `sfy24__Category__c` (`Cell`, `Cluster`, `Resource`) | factory |
| parent team / cluster of a cell | `sfy24__Team__c.sfy24__Parent_Team__c` | factory |
| team lead | `sfy24__Team__c.sfy24__Team_Lead__c` (Employee) | factory |
| team member, team membership | `sfy24__EmployeeTeam__c` (Employee, Team) | factory |
| skill (definition) | `sfy24__Employee_Skill__c` | factory |
| employee's skill and level | `sfy24__Employee_Skill_Assignment__c` (`sfy24__Skill_Level__c`) | factory |
| skill required by team / operation / operation type | `sfy24__TeamSkill__c`, `sfy24__OperationSkill__c`, `sfy24__Operation_Type_Skill__c` | factory |
| training, course | `sfy24__Training__c`; employee's training `sfy24__Employee_Training__c` (status `Open Request`, `To Start`, `Ongoing`, `Succeeded`, `Failed`, `Declined`) | factory |
| equipment, machine | `sfy24__Equipment__c`; team link `sfy24__TeamEquipment__c`; use on work `sfy24__Equipment_Assignment__c` | factory |
| OEE | `sfy24__OEE__c` (Availability, Performance, Quality, OEE formulas) via `sfy24__EquipmentAssignment__c` | factory |
| incident, issue, breakdown | `sfy24__Incident__c` (Status, Subject, Equipment, Operation, ProductionOrder) | factory |

## Time (24Factory)

| Term | Object / field | Owner |
|---|---|---|
| time registration, timesheet(s), hours, clocking, time entry, time tracking | `sfy24__Time_Entry__c` (`sfy24__Employee__c`, `sfy24__Start__c`, `sfy24__Stop__c`, `sfy24__Duration_Hours__c`, `sfy24__Operation__c`, `sfy24__ProductionOrder__c`, `sfy24__Time_Activity__c`, `sfy24__Comment__c`). Stop null = running | factory |
| activity, time activity (e.g. work, break, setup) | `sfy24__Time_Activity__c` (Name, `sfy24__Activity_Code__c`, `sfy24__isActive__c`); presets `sfy24__TimeActivityPreset__c` | factory |
| absence, time off, leave, vacation, sickness | `sfy24__Time_Off__c` (Employee, `sfy24__Date__c`, `sfy24__Start_Date__c`, `sfy24__End_Date__c`, `sfy24__Type__c` text, `sfy24__Status__c` text, `sfy24__Duration_Minutes__c`) | factory |
| company holiday / closing day | `sfy24__Company_Time_Off__c` (`sfy24__Date__c`) | factory |
| employee schedule, shift, planned/actual presence | `sfy24__EmployeePlanning__c` (`sfy24__Type__c`: `DEFAULT`, `VACATION`, `SICKNESS`, `OTHER`; planned and actual start/end) | factory |
| work schedule (calendar of working hours) | `sfy24__WorkSchedule__c`, lines `sfy24__WorkScheduleLine__c` | planning |
| output, produced quantity, scrap | `sfy24__Operation_Output_Trace__c` (Type, `sfy24__Quantity_Completed__c`); scrap `sfy24__OperationScrap__c` | factory |

## Production (24Factory)

| Term | Object / field | Owner |
|---|---|---|
| production order, work order, job, project | `sfy24__ProductionOrder__c` (status `sfy24__ProductionOrder_Status__c`, `sfy24__Delivery_Date__c`, `sfy24__Product__c`, `sfy24__Quantity__c`, `sfy24__Account__c`, `sfy24__Priority__c`, `sfy24__Project_Manager__c`) | factory |
| sub production order | `sfy24__ProductionOrder__c.sfy24__Parent_ProductionOrder__c` | factory |
| operation, task, step | `sfy24__Operation__c` (Name autonumber, `sfy24__Subject__c`, `sfy24__Status__c`, `sfy24__Team__c`, `sfy24__Production_Order__c`, `sfy24__Start_Date__c`, `sfy24__End_Date__c`, `sfy24__Quantity_Completed__c`, `sfy24__Percentage_completion__c`) | factory |
| who works on an operation / assignment | `sfy24__Operation_Employee__c` (Employee, Operation, Team, planned start/end) | factory |
| operation type (template of an operation) | `sfy24__Operation_Type__c`; production type `sfy24__ProductionOrderType__c` | factory |
| operation dependency, predecessor | `sfy24__OperationDependency__c`, `sfy24__Operation__c.sfy24__Predecessor__c` | factory |
| materials, components, bill of materials | `sfy24__Operation_Product__c` (Product, Quantity, Status, Stock) | factory |
| product, item, article | `Product2` (standard, with sfy24 custom fields) | factory |
| customer | `Account` (standard) | factory |
| order pool | `sfy24__Order_Pool_Setting__c` (UI configuration; orders themselves are ProductionOrder/Operation) | factory |
| batch, lot | `sfy24__Batch__c` | factory |
| serial number | `sfy24__SerialNumber__c`, assignment `sfy24__SerialNumberAssignment__c` | factory |
| routing, flow between teams | `sfy24__Operation_Routing__c` (From team, To team, Status `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`) | factory |
| POLCA card, paired cell, loop between teams | `sfy24__POLCA_Paired_Cell__c` (From, To, `sfy24__NumberCards__c`, `sfy24__Claimed_Cards__c`, Status `Free`/`Used`) | factory |
| team cockpit, team viewer | `sfy24__TeamviewerSetting__c` and child `sfy24__TeamviewerSetting*__c` (configuration; live data = operations/routings) | factory |
| MCT (manufacturing critical-path time) | `sfy24__MctMap__c`, `sfy24__MctMapSequence__c`, `sfy24__MctMapStep__c` | factory |
| planning version / allocation (planning service output) | `sfy24__PlanningVersion__c`, `sfy24__PlanningAllocation*__c` | factory |
| warehouse | `sfy24__Warehouse__c`, `sfy24__StorageLocation__c`, `sfy24__WmsZone__c`, `sfy24__WmsLocation__c`, `sfy24__WmsProductStock__c`, `sfy24__WmsProductMovement__c`, `sfy24__WmsHandlingUnit__c`, `sfy24__LogisticUnit__c` | factory |

## Planning (24Planning)

| Term | Object | Owner |
|---|---|---|
| data source (what the planner shows: events, resources) | `sfy24__DataSource__c` | planning |
| data set (a planner view made of data sources) | `sfy24__DataSet__c`, link `sfy24__DataSetDataSource__c` | planning |
| planner view / saved filter | `sfy24__PlannerFilter__c`, view preset on `sfy24__DataSet__c.sfy24__View_Preset__c` | planning |
| time highlight | `sfy24__TimeHighlight__c`, `sfy24__TimeHighlightPreset__c` | planning |
| per-user planner settings | `sfy24__UserPlanningSettings__c` | planning |
| work schedule | `sfy24__WorkSchedule__c`, `sfy24__WorkScheduleLine__c` | planning |

The planner reads other objects (operations, time off...) through DataSource records; planned data lives in the source objects, not in `sfy24__Event__c` (no fields).

## Checklists (24Checklist)

| Term | Object / field | Owner |
|---|---|---|
| checklist (template) | `sfy24__Checklist__c` (Active, Published, Version) | checklist |
| check (a single item) | `sfy24__Check__c`; template link `sfy24__ChecklistCheck__c` | checklist |
| checklist result, filled-in checklist, instance | `sfy24__ChecklistResult__c` (`sfy24__RelatedRecord__c` text Id of the target, `sfy24__Completed_By__c`, `sfy24__Completed_On__c`) | checklist |
| check result, answer | `sfy24__CheckResult__c` (`sfy24__Value__c`, `sfy24__Confirmed_By__c`, `sfy24__Confirmed_On__c`) | checklist |
| checklist data (flattened input values) | `sfy24__Checklist_Data__c` | checklist |

## 24Utils (shared)

| Term | Object | Owner |
|---|---|---|
| log | `sfy24__X24Log__c` | core |
| release info | `sfy24__Release_Info__c` | core |
| flow integration (reusable Flow actions in UI) | `sfy24__FlowIntegration__c`, `sfy24__FlowIntegrationLink__c` | core |

