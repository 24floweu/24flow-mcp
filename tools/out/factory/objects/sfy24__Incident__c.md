# Incident (sfy24__Incident__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Incident Name (AutoNumber, format IN-{00000})

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Incidents__r) |
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__Incidents__r) |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationIncidents__r) |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__Incidents__r) |
| sfy24__Remarks__c | Remarks | LongTextArea | length 32768 |
| sfy24__Status__c | Status | Picklist | global value set `Status`; restricted; values: `New`, `Ongoing`, `Escalated`, `Finished` |
| sfy24__Subject__c | Subject | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
