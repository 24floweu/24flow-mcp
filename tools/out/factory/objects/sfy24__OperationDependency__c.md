# Operation Dependency (sfy24__OperationDependency__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: An operation dependency defines the logical relationship between two operations. It determines when and in what order operations can be started or completed based on each other.
- Name field: Name (AutoNumber, format OD-{0000})

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FromOperation__c | From Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__FromOperation__r; child relationship sfy24__FromOperation_Dependencies__r); required |
| sfy24__FromOperationSequence__c | From Sequence | Formula | formula (returns Number); precision 4, scale 0; help: Sequence of the From operation. |
| sfy24__FromOperationSubject__c | From Subject | Formula | formula (returns Text); help: Subject of the From operation. |
| sfy24__FromOperationTeamName__c | From Team Name | Formula | formula (returns Text); help: Team name of the From operation. |
| sfy24__LagTimeMinutes__c | Lag Time (Minutes) | Number | precision 18, scale 0 |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__OperationDependencies__r); help: Production order related to the operation dependency |
| sfy24__ToOperation__c | To Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__ToOperation__r; child relationship sfy24__ToOperation_Dependencies__r); required |
| sfy24__ToOperationSequence__c | To Sequence | Formula | formula (returns Number); precision 4, scale 0; help: Sequence of the To operation. |
| sfy24__ToOperationSubject__c | To Subject | Formula | formula (returns Text); help: Subject of the To operation. |
| sfy24__ToOperationTeamName__c | To Team Name | Formula | formula (returns Text); help: Team name of the To operation. |
| sfy24__Type__c | Type | Picklist | global value set `OperationDependencyTypes`; restricted; values: `2` (End To Start), `0` (Start To Start), `3` (End To End), `1` (Start To End); required; help: Type of operation dependency (Start To Start, End To Start,...) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
