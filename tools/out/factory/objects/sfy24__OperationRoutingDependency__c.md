# Operation Routing Dependency (sfy24__OperationRoutingDependency__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: An operation dependency defines the logical relationship between two operation routings. It determines when and in what order operation routings can be started or completed based on each other.
- Name field: Name (AutoNumber, format ORD-{0000})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FromOperationRouting__c | From Operation Routing | Lookup | Lookup → sfy24__Operation_Routing__c (relationship sfy24__FromOperationRouting__r; child relationship sfy24__FromOperation_Routing_Dependencies__r); required |
| sfy24__FromOpRoutingFromTeamName__c | From Routing From Team | Formula | formula (returns Text); help: From team name of the From operation routing. |
| sfy24__FromOpRoutingLevel__c | From Routing Level | Formula | formula (returns Number); precision 18, scale 0; help: Level of the From operation routing. |
| sfy24__FromOpRoutingSequence__c | From Routing Sequence | Formula | formula (returns Number); precision 5, scale 0; help: Sequence of the From operation routing. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__OperationRoutingDependencies__r); help: Production order related to the operation routing dependency |
| sfy24__ToOperationRouting__c | To Operation Routing | Lookup | Lookup → sfy24__Operation_Routing__c (relationship sfy24__ToOperationRouting__r; child relationship sfy24__ToOperation_Routing_Dependencies__r); required |
| sfy24__ToOpRoutingFromTeamName__c | To Routing From Team | Formula | formula (returns Text); help: From team name of the To operation routing. |
| sfy24__ToOpRoutingLevel__c | To Routing Level | Formula | formula (returns Number); precision 18, scale 0; help: Level of the To operation routing. |
| sfy24__ToOpRoutingSequence__c | To Routing Sequence | Formula | formula (returns Number); precision 5, scale 0; help: Sequence of the To operation routing. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
