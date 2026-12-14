# Classification Record Value (sfy24__ClassificationRecordValues__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Stores the actual assigned classification values in records.
- Name field: Classification Record Value Name (Text)

## Fields (17)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CharacteristicName__c | Characteristic Name | Formula | formula (returns Text) |
| sfy24__ClassCharacteristic__c | Class Characteristic Assignment | Lookup | Lookup → sfy24__ClassificationClassCharacteristic__c (relationship sfy24__ClassCharacteristic__r; child relationship sfy24__ClassificationRecordValues__r); help: Lookup to the class characteristic assignment |
| sfy24__ClassName__c | Class Name | Formula | formula (returns Text) |
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__ClassificationRecordValues__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__ClassificationRecordValues__r) |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__ClassificationRecordValues__r) |
| sfy24__RecordId__c | Record Id | Text | length 32; help: The record id of the record to which this class characteristic value is assigned. |
| sfy24__SerialNumber__c | Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__SerialNumber__r; child relationship sfy24__ClassificationRecordValues__r) |
| sfy24__ValueBoolean__c | Value Boolean | Checkbox | default `false` |
| sfy24__ValueDate__c | Value Date | Date |  |
| sfy24__ValueDateTime__c | Value Date Time | DateTime |  |
| sfy24__ValueLongText__c | Value Long Text | LongTextArea | length 32768 |
| sfy24__ValueNumber__c | Value Number | Number | precision 18, scale 5 |
| sfy24__ValueRaw__c | Value Raw | Text | length 255 |
| sfy24__ValueRichText__c | Value Rich Text | Html | length 32768 |
| sfy24__ValueText__c | Value Text | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
