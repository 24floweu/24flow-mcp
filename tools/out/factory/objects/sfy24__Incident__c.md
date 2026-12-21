# Incident (sfy24__Incident__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Incident Name (AutoNumber, format IN-{00000})

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Incidents__r) |
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__Incidents__r) |
| sfy24__FromTeam__c | From Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__FromTeam__r; child relationship sfy24__IncidentsCreatedByTeam__r); help: Team which created the incident. |
| sfy24__FromTeamName__c | From Team Name | Formula | formula (returns Text); help: Automatically displays the name of the From Team based on the lookup field. |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationIncidents__r) |
| sfy24__OperationSubject__c | Operation Subject | Formula | formula (returns Text); help: Automatically shows the Operation subject based on the lookup value. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__Incidents__r) |
| sfy24__ProductionOrderName__c | Production Order Name | Formula | formula (returns Text); help: Automatically shows the Production Order name based on the lookup value. |
| sfy24__Remarks__c | Remarks | LongTextArea | length 32768 |
| sfy24__Status__c | Status | Picklist | global value set `Status`; restricted; values: `New`, `Ongoing`, `Escalated`, `Finished` |
| sfy24__Subject__c | Subject | Text | length 255 |
| sfy24__ToTeam__c | To Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__ToTeam__r; child relationship sfy24__IncidentsEscalatedToTeam__r); help: Team to which the incident is escalated or by which it will be resolved. |
| sfy24__ToTeamName__c | To Team Name | Formula | formula (returns Text); help: Automatically displays the name of the To Team based on the lookup field. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
