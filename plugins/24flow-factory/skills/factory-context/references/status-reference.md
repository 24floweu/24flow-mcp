# Status and picklist reference (24Factory)

Exact stored values from the generated schema. Use the stored value in SOQL, never the label. `(label)` shows where it differs.

## Production Order `sfy24__ProductionOrder__c`

| Field | Values |
|---|---|
| `sfy24__ProductionOrder_Status__c` | `Scheduled`, `Released`, `In_Progress` (label "In Progress"), `Done` |
| `sfy24__IsReleased__c` / `sfy24__IsFinished__c` | checkboxes; Finished means all operations finished |
| `sfy24__WIP_Control_System_PO__c` | `KANBAN`, `CONWIP`, `POLCA`, `POLCA Time` |
| `sfy24__Generation_Mode__c` | `Disable`, `Immediate`, `Scheduled` |

Open PO = status not `Done`. Late PO = `Delivery_Date__c < TODAY` and not `Done`.

## Operation `sfy24__Operation__c`

| Field | Values |
|---|---|
| `sfy24__Status__c` | `New`, `In Progress`, `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled` |
| `sfy24__Status_Category__c` | `New`, `InProgress`, `OnHold`, `Completed`, `Closed`, `None`, `CannotComplete`, `Canceled` |
| `sfy24__Duration_Type__c` | `Hours`, `Minutes` |
| `sfy24__TouchTimeDurationType__c`, `sfy24__NonTouchTimeDurationType__c` | `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item` |
| Flags | `sfy24__Is_Released__c`, `sfy24__Is_Finished__c`, `sfy24__Is_Closed__c` |

Open operation = `Is_Finished__c = false` and `Status__c NOT IN ('Completed','Closed','Canceled')`. Started but not finished = `Status__c = 'In Progress'`.

## Operation Routing `sfy24__Operation_Routing__c`

`sfy24__Status__c` (global value set `Operation_Routing_Status`): `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`.

| Status | Meaning |
|---|---|
| `INIT` | created, not yet in the flow |
| `EXPECTED` | the predecessor routing is being processed; this one is coming |
| `INBUFFER` | ready: waiting in the From team's buffer to be claimed |
| `INPROCESS` | claimed (POLCA cards/time reserved); the From team is working |
| `DONE` | From team finished, cards released |

Same values are used by `TeamviewerSettingItem__c.Status__c`, `TeamviewerSettingAction__c.Status__c`, `TeamviewerSettingFlow__c.From_Status__c/To_Status__c`.

## POLCA Paired Cell `sfy24__POLCA_Paired_Cell__c`

`sfy24__Status__c`: `Free`, `Used`.

## Operation Product (material) `sfy24__Operation_Product__c`

`sfy24__Status__c`: `Draft`, `Assigned`, `On Order`, `In Stock`, `Picked`, `Confirmed`, `Problem`. `sfy24__Stock_Type__c`: `Floor`, `Grab`, `Kitting`, `Warehouse`. `sfy24__Stock_ok__c` is a formula checkbox (stock greater than required quantity).

## Time

| Object.field | Values |
|---|---|
| `sfy24__Time_Activity__c.sfy24__StopType__c` | `Confirm Quantity` (label Quantity), `Confirm Flag` (Finished), `Percentage of completion` (Progress) |
| `sfy24__Time_Entry__c.sfy24__StopType__c` | formula text of the activity stop type |
| `sfy24__Time_Entry__c.sfy24__Confirm__c` | checkbox "Completed": marks the operation finished; set automatically at 100% or when quantity reaches required |
| `sfy24__Time_Off__c.sfy24__Status__c`, `sfy24__Type__c` | free text, no picklist: query distinct values before filtering |
| `sfy24__EmployeePlanning__c.sfy24__Type__c` | `DEFAULT` (Default), `VACATION` (Vacation), `SICKNESS` (Sickness), `OTHER` (Other) |

Running entry: `Stop__c = NULL`.

## Skills and training

| Field | Values |
|---|---|
| `sfy24__Employee_Skill_Assignment__c.sfy24__Skill_Level__c`, `sfy24__TeamSkill__c.sfy24__SkillLevel__c`, `sfy24__TrainingSkill__c.sfy24__SkillLevel__c` | `Level 1`, `Level 2`, `Level 3`, `Level 4` |
| `sfy24__Training__c.sfy24__Start_Level__c` | `Level 0`, `Level 1`, `Level 2`, `Level 3` |
| `sfy24__Training__c.sfy24__New_Level__c` | `Level 1`, `Level 2`, `Level 3`, `Level 4` |
| `sfy24__Employee_Training__c.sfy24__Status__c` | `Open Request`, `To Start`, `Ongoing`, `Succeeded`, `Failed`, `Declined` |

Open training = `Open Request`, `To Start`, `Ongoing`.

## Incident `sfy24__Incident__c`

`sfy24__Status__c` (global value set `Status`): `New`, `Ongoing`, `Escalated`, `Finished`. Open incident = not `Finished`.

## Equipment ANDON `sfy24__Equipment__c.sfy24__ANDON_Status__c`

| Value | Label |
|---|---|
| `Green` | Running |
| `Orange` | Warning Problem (maintenance required) |
| `Red` | Halted (unplanned stop) |
| `White` | Completed |
| `Blue` | Quality Problem |

## Output and scrap

| Field | Values |
|---|---|
| `sfy24__Operation_Output_Trace__c.sfy24__Type__c` | `Output`, `Scrap`, `Rework` |
| `sfy24__OperationScrap__c.sfy24__Reason__c` | `Communication errors`, `Improper setup`, `Manual processes`, `Operator error`, `Poor equipment maintenance`, `Poor tool maintenance`, `Poor tool quality`, `Training issues` |

## Planning

| Field | Values |
|---|---|
| `sfy24__PlanningVersion__c.sfy24__Status__c` | `Draft`, `Executing`, `Transferring`, `Transferred`, `Allocating`, `Allocated`, `Publishing`, `Published`, `Archived`, `Error` |
| `sfy24__PlanningVersion__c.sfy24__PlanningTimeUnit__c` | `min` (Minutes), `hr` (Hours), `day` (Days) |
| `sfy24__PlanningVersion__c.sfy24__PlanningTerminationLimit__c` | `Short`, `Medium`, `Long` |
| `sfy24__OperationDependency__c.sfy24__Type__c` | `2` End To Start, `0` Start To Start, `3` End To End, `1` Start To End |

## Team

`sfy24__Team__c.sfy24__Category__c`: `Cell`, `Cluster`, `Resource`.

## Team Cockpit setting

`sfy24__TeamviewerSetting__c.sfy24__ViewType__c`: `OPERATION`, `OPERATION_ROUTING`. `sfy24__TeamReference__c` defaults to `sfy24__From__c` (the routing field that identifies the team shown).
