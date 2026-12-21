# Planning Allocation Operation Run (sfy24__PlanningAllocationOperationRun__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Version-scoped equivalent of Operation Run. Stores simulated run/slot data for an operation under a Planning Version without modifying live Operation Runs.
- Name field: Number (AutoNumber, format PAOR-{0})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: Unique external identifier for upserting simulated runs (e.g. VersionExtId:OperationId:RunSlotKey). |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__PlanningAllocationOperationRuns__r); help: The operation this simulated run/slot belongs to within the planning version. |
| sfy24__PlannedStart__c | Planned Start | DateTime | help: Simulated start date/time for this operation run in the planning version. |
| sfy24__PlannedStop__c | Planned Stop | DateTime | help: Simulated end date/time for this operation run in the planning version. |
| sfy24__PlanningAllocationOperation__c | Planning Allocation Operation | Lookup | Lookup → sfy24__PlanningAllocationOperation__c (relationship sfy24__PlanningAllocationOperation__r; child relationship sfy24__PlanningAllocationOperationRuns__r); required; help: Parent planning allocation operation for this simulated run/slot. |
| sfy24__PlanningVersion__c | Planning Version | MasterDetail | MD → sfy24__PlanningVersion__c (relationship sfy24__PlanningVersion__r; child relationship sfy24__PlanningAllocationOperationRuns__r); help: The planning version this simulated operation run belongs to. |
| sfy24__QuantityRequired__c | Quantity Required | Number | precision 18, scale 2; default `0`; help: Simulated quantity required for this operation run. |
| sfy24__QuantityRequiredCumulative__c | Quantity Required Cumulative | Number | precision 18, scale 2; default `0`; help: Simulated cumulative quantity required for this operation run. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
