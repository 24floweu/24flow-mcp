# Planning Allocation Operation (sfy24__PlanningAllocationOperation__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The planning allocation for the operation derived from the record set in Planning Allocation General by the planning service (or value has been immediately set).
- Name field: Number (AutoNumber, format PAO-{0})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__PlanningAllocationsOperationEquipment__r); help: The simulated equipment for this operation in this planning version. |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__PlanningAllocationsOperation__r) |
| sfy24__PlannedStart__c | Planned Start | DateTime |  |
| sfy24__PlannedStop__c | Planned Stop | DateTime |  |
| sfy24__PlanningAllocationGeneral__c | Planning Allocation General | Lookup | Lookup → sfy24__PlanningAllocationSource__c (relationship sfy24__PlanningAllocationGeneral__r; child relationship sfy24__PlanningAllocationsOperation__r); help: No master/detail relation because it is possible that there is no general planning allocation based on the company's context. E.g. planning service is not used… |
| sfy24__PlanningVersion__c | Planning Version | MasterDetail | MD → sfy24__PlanningVersion__c (relationship sfy24__PlanningVersion__r; child relationship sfy24__Planning_Allocations_Operation__r) |
| sfy24__Team__c | Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__PlanningAllocationsOperationTeam__r); help: The simulated team for this operation in this planning version. |

## Child relationships

- sfy24__PlanningAllocationOperationRun__c.sfy24__PlanningAllocationOperation__c (relationship `sfy24__PlanningAllocationOperationRuns__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
