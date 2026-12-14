# Serial Number (sfy24__SerialNumber__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: A unique identifier assigned to a specific product, component, or assembly in manufacturing. It enables traceability across production, quality control, inventory, and after-sales service, ensuring full visibility into the item's lifecycle from production to end-of-life.
- Name field: Serial Number Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__ParentSerialNumber__c | Parent Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__ParentSerialNumber__r; child relationship sfy24__SerialNumbers__r); help: Links to the serial number of the higher-level assembly or enclosure that contains this component. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Serial_Numbers__r) |

## Child relationships

- sfy24__ClassificationRecordValues__c.sfy24__SerialNumber__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__SerialNumber__c.sfy24__ParentSerialNumber__c (relationship `sfy24__SerialNumbers__r`)
- sfy24__SerialNumberAssignment__c.sfy24__SerialNumber__c (relationship `sfy24__SerialNumberAssignments__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
