# Classification Class Characteristic (sfy24__ClassificationClassCharacteristic__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Link a classification characteristic to a - class.
- Name field: Classification Class Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Characteristic__c | Characteristic | MasterDetail | MD → sfy24__ClassificationCharacteristic__c (relationship sfy24__Characteristic__r; child relationship sfy24__ClassificationClassCharacteristic__r) |
| sfy24__Class__c | Class | MasterDetail | MD → sfy24__ClassificationClass__c (relationship sfy24__Class__r; child relationship sfy24__ClassificationClassCharacteristic__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Sequence__c | Sequence | Number | precision 5, scale 0; default `10`; help: Sequence number to sort the characteristic display. |

## Child relationships

- sfy24__ClassificationRecordValues__c.sfy24__ClassCharacteristic__c (relationship `sfy24__ClassificationRecordValues__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
