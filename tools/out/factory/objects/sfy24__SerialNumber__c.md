# Serial Number (sfy24__SerialNumber__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: A unique identifier assigned to a specific product, component, or assembly in manufacturing. It enables traceability across production, quality control, inventory, and after-sales service, ensuring full visibility into the item's lifecycle from production to end-of-life.
- Name field: Serial Number Name (Text)

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Batch__c | Batch | Lookup | Lookup → sfy24__Batch__c (relationship sfy24__Batch__r; child relationship sfy24__SerialNumbers__r); help: The manufacturing or procurement batch this item belongs to. Used for traceability and managing recalls. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__MainSerialNumber__c | Main Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__MainSerialNumber__r; child relationship sfy24__HierarchyComponents__r); help: Identifies the root serial number of this hierarchy. Used together with Parent Serial Number to represent full genealogy. |
| sfy24__ParentSerialNumber__c | Parent Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__ParentSerialNumber__r; child relationship sfy24__SerialNumbers__r); help: Links to the serial number of the higher-level assembly or enclosure that contains this component. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Serial_Numbers__r) |
| sfy24__SerialNumberCode__c | Serial Number Code | Text | length 80; help: Serial tracking code for this item. Unique in combination with product per your org rules. |

## Child relationships

- sfy24__ClassificationRecordValues__c.sfy24__SerialNumber__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__SerialNumber__c.sfy24__MainSerialNumber__c (relationship `sfy24__HierarchyComponents__r`)
- sfy24__SerialNumber__c.sfy24__ParentSerialNumber__c (relationship `sfy24__SerialNumbers__r`)
- sfy24__SerialNumberAssignment__c.sfy24__SerialNumber__c (relationship `sfy24__SerialNumberAssignments__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
