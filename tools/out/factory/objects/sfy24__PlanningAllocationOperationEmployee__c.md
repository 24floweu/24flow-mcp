# Planning Allocation Operation Employee (sfy24__PlanningAllocationOperationEmployee__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The planning allocation for the operation employee derived from the record set in Planning Allocation General by the planning service (or value has been immediately set).
- Name field: Number (AutoNumber, format PAE-{0})

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Planning_Allocations_Operation_Employee__r); help: The employee which is planned for the selected operation in this planning version. |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__PlanningAllocationsOperationEmployee__r); help: The operation for which the selected employee is planned in this planning version |
| sfy24__PlannedStart__c | Planned Start | DateTime |  |
| sfy24__PlannedStop__c | Planned Stop | DateTime |  |
| sfy24__PlanningAllocationSource__c | Planning Allocation Source | Lookup | Lookup → sfy24__PlanningAllocationSource__c (relationship sfy24__PlanningAllocationSource__r; child relationship sfy24__PlanningAllocationsOperationEmployee__r); help: No master/detail relation because it is possible that there is no general planning allocation based on the company's context. E.g. planning service is not used… |
| sfy24__PlanningVersion__c | PlanningVersion | MasterDetail | MD → sfy24__PlanningVersion__c (relationship sfy24__PlanningVersion__r; child relationship sfy24__PlanningAllocationsOperationEmployee__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
