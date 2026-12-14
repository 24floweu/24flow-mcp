# Serial Number Assignment (sfy24__SerialNumberAssignment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Defines when a serial number is linked to a specific operation or production order within the manufacturing process.
- Name field: Serial Number Assignment Name (AutoNumber, format SNA-{000000000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__SerialNumberAssignments__r) |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__SerialNumberAssignments__r) |
| sfy24__SerialNumber__c | Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__SerialNumber__r; child relationship sfy24__SerialNumberAssignments__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
