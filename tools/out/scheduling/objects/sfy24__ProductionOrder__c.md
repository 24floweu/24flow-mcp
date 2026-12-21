# ProductionOrder__c (sfy24__ProductionOrder__c)

- App: scheduling
- Kind: Custom Object

## Fields (18)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DeliveryDateEur__c | DeliveryDateEur | Formula | formula (returns Text) |
| sfy24__NonTouchTimeDurationType__c | Non-Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time field. |
| sfy24__NonTouchTimeQRM__c | Non-Touch Time | Number | precision 18, scale 2; help: The Waiting/Buffer time for the parent production order to start when the sub production order(s) is finished. |
| sfy24__NonTouchTimeQrmMinutes__c | Non-Touch Time Minutes | Formula | formula (returns Number); precision 18, scale 2; help: Ceiled summation in minutes of Non-Touch Time. Used for scheduling input. |
| sfy24__Planning24_Color__c | 24Planning Color | Formula | formula (returns Text); help: Background Color for 24planning. |
| sfy24__Planning24_Color_Text__c | 24Planning Color Text | Formula | formula (returns Text); help: The color of the text of the event in 24planning. |
| sfy24__Planning24_Name__c | 24Planning Name | Formula | formula (returns Text); help: Event Name in 24Planning. |
| sfy24__Schedule__c | Schedule | Checkbox | default `false`; help: Marks the order for scheduling based on 'Schedule Start Field' and 'Schedule Type'. Processed by the batch class 'SchedMtoProdOrdersBatch' (unchecks on success… |
| sfy24__Schedule_Error_Message__c | Schedule Error Message | LongTextArea | length 5000; help: Error Message during update of the production order after running SchedMtoProdOrdersBatch. |
| sfy24__Schedule_From_Operation__c | Schedule From Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Schedule_From_Operation__r; child relationship sfy24__Production_Orders__r); help: Set the operation from which to start together with a ‘Schedule Type’. Scheduling is always done from the standard operation start/end dates. ‘Backward/Forward… |
| sfy24__Schedule_Planning_Version__c | Schedule Planning Version | Text | length 255; help: External Id of the Planning Version for simulation. Leave blank to commit calculated dates to live Operations. When set, dates are saved to Planning Allocation… |
| sfy24__Schedule_Setting__c | Schedule Setting | Text | length 255; help: Setting name to be used from custom meta data 24Flow - Schedule4MTO - Settings. E.g. set the desired value via a record triggered flow before create, retrieve… |
| sfy24__Schedule_Simulation_Order__c | Schedule Simulation Order | Checkbox | default `false`; help: Flag in case the production order is a simulation. Taken into account for a separate 'simulation' capacity number. This way you can see a number with 'real' pr… |
| sfy24__Schedule_Start_Field__c | Schedule Reference Date | Picklist | restricted; values: `sfy24__Delivery_Date__c`, `sfy24__Planned_End__c`, `sfy24__Planned_End_DateTime__c`, `sfy24__Planned_Start__c`, `sfy24__Planned_Start_DateTime__c`; help: The date value of the field selected here defines the starting point for scheduling calculations. All scheduling logic will use this date as the reference. |
| sfy24__Schedule_Type__c | Schedule Type | Picklist | restricted; values: `Backward` (Backward (across hierarchy)), `Forward` (Forward (across hierarchy)), `Backward/Forward` (Backward/Forward (across hierarchy)), `Backward/Forward Operation History`, `Forward Single Level` (Forward (this order only)), `Backward Single Level` (Backward (this order only)), `Backward/Forward Single Level` (Backward/Forward (this order only)); help: Schedule from an order or operation. Backward or Forward: Calculate operations dates from the order’s field set in ‘Schedule Reference Date. Backward/Forward o… |
| sfy24__ScheduledFromProductionOrder__c | Scheduled From Production Order | Checkbox | default `false`; help: Set during the scheduling from production orders in batch 'SchedMtoProdOrdersBatch'. Unset when 'SchedMtoProdOrdersBatch' is finished. This way you can create… |
| sfy24__ScheduledRebounce__c | Rebounced | Checkbox | default `false`; help: Indicates that scheduling occurred and some operations were planned in the past, so they 'rebounced' (moved forward) to fit the available schedule. |
| sfy24__ScheduleFromOperationLock__c | Schedule From Operation Lock | Checkbox | default `false`; help: If this field is checked true on an operation and set in the Sched4Mto custom meta data setting Schedule From Operation Lock, that operation will be "locked" a… |

## Child relationships

- sfy24__Batch__c.sfy24__ProductionOrder__c (relationship `sfy24__Batches__r`)
- sfy24__ClassificationRecordValues__c.sfy24__ProductionOrder__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__Equipment_Assignment__c.sfy24__Production_Order__c (relationship `sfy24__Equipment_Assignments__r`)
- sfy24__Incident__c.sfy24__ProductionOrder__c (relationship `sfy24__Incidents__r`)
- sfy24__Operation__c.sfy24__Production_Order__c (relationship `sfy24__Operations__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Production_Order__c (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__Operation_Product__c.sfy24__Production_Order__c (MD) (relationship `sfy24__Operation_Products__r`)
- sfy24__Operation_Routing__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__Operation_Routing__r`)
- sfy24__OperationDependency__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationDependencies__r`)
- sfy24__OperationInputTrace__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__OperationRoutingDependency__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationRoutingDependencies__r`)
- sfy24__OperationScrap__c.sfy24__Production_Order__c (MD) (relationship `sfy24__Operation_Scraps__r`)
- sfy24__PlanningAllocationProductionOrder__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__PlanningAllocationsProduction_Order__r`)
- sfy24__ProductionOrder__c.sfy24__Parent_ProductionOrder__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__ProductionOrder__c.sfy24__Predecessor__c (relationship `sfy24__ProductionOrderPredecessor__r`)
- sfy24__ProductionOrderGenerationRun__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__ProductionOrderGenerationRuns__r`)
- sfy24__SerialNumberAssignment__c.sfy24__ProductionOrder__c (relationship `sfy24__SerialNumberAssignments__r`)
- sfy24__Time_Entry__c.sfy24__ProductionOrder__c (relationship `sfy24__Time_Entries__r`)
- sfy24__WmsProductMovement__c.sfy24__Production_Order__c (relationship `sfy24__Product_Movements__r`)

## Validation rules

- ScheduleFromOperationNotSet (active): Backward/Forward schedule type only works if you give an operation to schedule from.

## Record types

(none)

## Field sets

(none)
