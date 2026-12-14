# Planning Allocation Source (sfy24__PlanningAllocationSource__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The planning allocations as determined by the planning service. These records can be dispersed towards designated planning objects like 'Planning Allocation Operation', 'Planning Allocation Employee' and 'Planning Allocation Production Order' if you want to keep the planning version into account and publish it later or immediately to Operation, Operation Employee or Production Order.
- Name field: Name (Text)

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__OperationId__c | Operation Id | Text | length 18; required |
| sfy24__PlanningRecordId__c | Planning Record Id | Text | length 18; required; help: The record id that is planned e.g. operation or operation employee. |
| sfy24__PlanningVersion__c | Planning Version | MasterDetail | MD → sfy24__PlanningVersion__c (relationship sfy24__PlanningVersion__r; child relationship sfy24__PlanningAllocationsSource__r) |
| sfy24__Start__c | Start | Number | precision 18, scale 0; help: The number of time (depending on the time unit) from the planning version baseline date or the allocation/operation predecessor to start the planning record. N… |
| sfy24__Stop__c | Stop | Number | precision 18, scale 0; help: The number of time (depending on the time unit) from the planning version baseline date or the allocation/operation predecessor to stop the planning record. No… |

## Child relationships

- sfy24__PlanningAllocationOperation__c.sfy24__PlanningAllocationGeneral__c (relationship `sfy24__PlanningAllocationsOperation__r`)
- sfy24__PlanningAllocationOperationEmployee__c.sfy24__PlanningAllocationSource__c (relationship `sfy24__PlanningAllocationsOperationEmployee__r`)
- sfy24__PlanningAllocationProductionOrder__c.sfy24__PlanningAllocationGeneral__c (relationship `sfy24__PlanningAllocationsProductionOrder__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
