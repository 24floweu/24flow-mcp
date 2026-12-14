# Employee Time Off (sfy24__Time_Off__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Time Off Name (Text)

## Fields (11)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Color__c | Color | Text | length 128; default `"#E53F2C"` |
| sfy24__Color_Text__c | Color Text | Text | length 128; default `"#000000"` |
| sfy24__Date__c | Date | Date |  |
| sfy24__Duration_Minutes__c | Duration Minutes | Number | precision 18, scale 0 |
| sfy24__Employee__c | Employee | MasterDetail | MD → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Time_Off__r) |
| sfy24__End_Date__c | End Date | DateTime |  |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Scheduled_Minutes__c | Scheduled Minutes | Number | precision 18, scale 0 |
| sfy24__Start_Date__c | Start Date | DateTime |  |
| sfy24__Status__c | Status | Text | length 255 |
| sfy24__Type__c | Type | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
