# Classification Characteristic (sfy24__ClassificationCharacteristic__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Defines the characteristics, or attributes, that can be assigned to a classification class.
- Name field: Classification Characteristic Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Description__c | Description | Text | length 255 |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__InputType__c | Input Type | Picklist | restricted; values: `Boolean`, `Long Text`, `Numeric`, `Rich Text`, `Text`; required |

## Child relationships

- sfy24__ClassificationClassCharacteristic__c.sfy24__Characteristic__c (MD) (relationship `sfy24__ClassificationClassCharacteristic__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
