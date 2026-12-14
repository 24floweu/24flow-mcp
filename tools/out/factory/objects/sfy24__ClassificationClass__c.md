# Classification Class (sfy24__ClassificationClass__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: 24flow Classifcation functionality should allow to group records together according to criteria that you define. You create classes for certain objects for example, product, production order, equipment, serialnumber. You can assign characteristics to your class. These describe the records that you classify in your class. This object is the Class Header Data: Contains general information about a d…
- Name field: Classification Class Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Description__c | Description | Text | length 255 |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__ObjectsApplicable__c | Objects Applicable | MultiselectPicklist | restricted; values: `sfy24__Equipment__c` (Equipment), `Product2` (Product), `sfy24__ProductionOrder__c` (Production Order), `sfy24__SerialNumber__c` (Serial Number) |

## Child relationships

- sfy24__ClassificationClassCharacteristic__c.sfy24__Class__c (MD) (relationship `sfy24__ClassificationClassCharacteristic__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
