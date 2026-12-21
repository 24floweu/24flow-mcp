# Operation__c (sfy24__Operation__c)

- App: scheduling
- Kind: Custom Object

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__SchedMtoDynamicDurationObjectName__c | Dynamic Duration Object Name | Text | length 80; help: Operation grouping logic allows to use Dynamic Duration Objects in order to fetch touch time using field values from the operation to query. Put the api name o… |
| sfy24__SchedMtoDynamicDurationRecordId__c | Dynamic Duration Record Id | Text | length 36; help: Operation grouping logic allows to use Dynamic Duration Objects in order to fetch touch time using field values from the operation to query. The used record id… |
| sfy24__SchedMtoEquipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__SchedMtoEquipment__r; child relationship sfy24__SchedMtoOperations__r); help: The Equipment/Machine that is scheduled for this operation. |
| sfy24__SchedMtoFrozenForPoScheduling__c | Frozen for Production Order Scheduling | Checkbox | default `false`; help: If this checkbox is selected, this operation is treated as frozen during Production Order scheduling. Its planned start and end dates (and underlying capacity)… |
| sfy24__SchedMtoPossibleEquipments__c | Possible Equipments | Text | length 255; help: Used in Operation Grouping. A comma separated list of Equipment Names, in sequence of desirability to assign operations to in the frozen period. So the logic w… |
| sfy24__SchedMtoQuantityToSchedule__c | Quantity To Schedule | Formula | formula (returns Number); precision 18, scale 2; help: This field can be used by Schedule4MTO logic in case of Quantity Based Scheduling. It shows how much open quantity there still is on the operation. |
| sfy24__Schedule_Error_Message__c | Schedule Error Message | LongTextArea | length 5000; help: Error Message during update of the operation after running SchedMtoProdOrdersBatch. |
| sfy24__ScheduledFromOperationGrouping__c | Scheduled From Operation Grouping | Checkbox | default `false`; help: Set during operation grouping. Unset when the Batch or Queueable is finished. This way you can create the required conditions in flows/triggers to make sure Op… |
| sfy24__ScheduledFromProductionOrder__c | Scheduled From Production Order | Checkbox | default `false`; help: Set during the scheduling from production orders in batch 'SchedMtoProdOrdersBatch'. Unset when 'SchedMtoProdOrdersBatch' is finished. This way you can create… |
| sfy24__ScheduledRebounce__c | Rebounced | Checkbox | default `false`; help: Indicates that scheduling occurred and some operations were planned in the past, so they 'rebounced' (moved forward) to fit the available schedule. |

## Child relationships

- sfy24__Batch__c.sfy24__Operation__c (relationship `sfy24__Batches__r`)
- sfy24__Equipment_Assignment__c.sfy24__Operation__c (relationship `sfy24__EquipmentAssignments__r`)
- sfy24__Incident__c.sfy24__Operation__c (relationship `sfy24__OperationIncidents__r`)
- sfy24__Operation__c.sfy24__Predecessor__c (relationship `sfy24__Predecessor_Operations__r`)
- sfy24__Operation_Employee__c.sfy24__Operation__c (relationship `sfy24__Operation_Employees__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Operation__c (MD) (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__Operation_Product__c.sfy24__Operation__c (relationship `sfy24__Operation_Products__r`)
- sfy24__OperationDependency__c.sfy24__FromOperation__c (relationship `sfy24__FromOperation_Dependencies__r`)
- sfy24__OperationDependency__c.sfy24__ToOperation__c (relationship `sfy24__ToOperation_Dependencies__r`)
- sfy24__OperationInputTrace__c.sfy24__Operation__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__OperationRun__c.sfy24__Operation__c (MD) (relationship `sfy24__OperationRuns__r`)
- sfy24__OperationScrap__c.sfy24__Operation__c (relationship `sfy24__OperationScraps__r`)
- sfy24__OperationSkill__c.sfy24__Operation__c (relationship `sfy24__OperationSkills__r`)
- sfy24__PlanningAllocationOperation__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationsOperation__r`)
- sfy24__PlanningAllocationOperationEmployee__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationsOperationEmployee__r`)
- sfy24__PlanningAllocationOperationRun__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationOperationRuns__r`)
- sfy24__ProductionOrder__c.sfy24__Schedule_From_Operation__c (relationship `sfy24__Production_Orders__r`)
- sfy24__SchedMtoOperationCapa__c.sfy24__Operation__c (MD) (relationship `sfy24__OperationCapacityCalculations__r`)
- sfy24__SerialNumberAssignment__c.sfy24__Operation__c (relationship `sfy24__SerialNumberAssignments__r`)
- sfy24__Time_Entry__c.sfy24__Operation__c (relationship `sfy24__Time_Entries__r`)
- sfy24__WmsProductMovement__c.sfy24__Operation__c (relationship `sfy24__Product_Movements__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
