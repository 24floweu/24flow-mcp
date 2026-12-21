# Operation Type Assignment Dependency (sfy24__ProdOrderOperTypeAssignDependency__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: An operation type assignment dependency defines the logical relationship between two operation type assignments on a production type. It determines when and in what order assignments can be started or completed based on each other for parallel path configuration.
- Name field: Name (AutoNumber, format OTAD-{0000})

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: Unique external identifier for this dependency record. |
| sfy24__FromOperationTypeAssignment__c | From Operation Type Assignment | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__FromOperationTypeAssignment__r; child relationship sfy24__FromOperTypeAssignDependencies__r); required; help: Operation type assignment that must start or finish before the To assignment, depending on Type. |
| sfy24__FromOpTypeAssignOperationType__c | From Operation Type | Formula | formula (returns Text); help: Operation type of the From operation type assignment. |
| sfy24__FromOpTypeAssignSequence__c | From Sequence | Formula | formula (returns Number); precision 5, scale 0; help: Sequence of the From operation type assignment. |
| sfy24__FromOpTypeAssignTeamName__c | From Team Name | Formula | formula (returns Text); help: Team name of the From operation type assignment. |
| sfy24__LagTimeMinutes__c | Lag Time (Minutes) | Number | precision 18, scale 0; help: Minutes of lag between the From and To operation type assignments. |
| sfy24__ProductionOrderType__c | Production Type | Lookup | Lookup → sfy24__ProductionOrderType__c (relationship sfy24__ProductionOrderType__r; child relationship sfy24__OperTypeAssignDependencies__r); help: Production type this dependency belongs to. Should match the production type of the From and To assignments. |
| sfy24__ToOperationTypeAssignment__c | To Operation Type Assignment | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__ToOperationTypeAssignment__r; child relationship sfy24__ToOperTypeAssignDependencies__r); required; help: Operation type assignment that depends on the From assignment, depending on Type. |
| sfy24__ToOpTypeAssignOperationType__c | To Operation Type | Formula | formula (returns Text); help: Operation type of the To operation type assignment. |
| sfy24__ToOpTypeAssignSequence__c | To Sequence | Formula | formula (returns Number); precision 5, scale 0; help: Sequence of the To operation type assignment. |
| sfy24__ToOpTypeAssignTeamName__c | To Team Name | Formula | formula (returns Text); help: Team name of the To operation type assignment. |
| sfy24__Type__c | Type | Picklist | global value set `OperationDependencyTypes`; restricted; values: `2` (End To Start), `0` (Start To Start), `3` (End To End), `1` (Start To End); required; help: Type of operation type assignment dependency (Start To Start, End To Start,...) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
