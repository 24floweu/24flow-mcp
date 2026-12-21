# Operation Run (sfy24__OperationRun__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The Operation Run object is designed to manage and track the execution segments of a larger Production Order Operation.
- Name field: Operation Run Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__End_Date__c | Planned End Date | DateTime |  |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationRuns__r) |
| sfy24__Start_Date__c | Planned Start Date | DateTime |  |

## Child relationships

- sfy24__SchedMtoOperationCapa__c.sfy24__OperationRun__c (relationship `sfy24__OperationCapacityCalculations__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
