# Account (Account)

- App: factory
- Kind: Standard Object extension
- Sharing model: ReadWrite (external: Private)

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Contact_Person__c | Contact Person | Lookup | Lookup → Contact (relationship sfy24__Contact_Person__r; child relationship sfy24__AccountsContactPerson__r) |
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |

## Child relationships

- sfy24__Equipment__c.sfy24__Account__c (relationship `sfy24__Equipments__r`)
- sfy24__Incident__c.sfy24__Account__c (relationship `sfy24__Incidents__r`)
- sfy24__Operation__c.sfy24__Account__c (relationship `sfy24__Operations__r`)
- sfy24__ProductionOrder__c.sfy24__Account__c (relationship `sfy24__ProductionOrderCustomer__r`)
- sfy24__ResourceAvailability__c.sfy24__Account__c (relationship `sfy24__Demo_Resource_Availabilities__r`)
- sfy24__ResourceCapacity__c.sfy24__Account__c (relationship `sfy24__Demo_Resource_Capacities__r`)
- sfy24__SapB1Address__c.sfy24__Account__c (relationship `sfy24__Addresses__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
