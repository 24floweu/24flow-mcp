# Equipment Planning (sfy24__EquipmentPlanning__c)

- App: scheduling
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format EP-{0})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualEnd__c | Actual End | DateTime |  |
| sfy24__ActualStart__c | Actual Start | DateTime |  |
| sfy24__Date__c | Date | Date |  |
| sfy24__DurationMinutes__c | Duration Minutes | Number | precision 18, scale 0 |
| sfy24__Equipment__c | Equipment | MasterDetail | MD → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__Equipment_Planning__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__MainType__c | Main Type | Picklist | restricted; values: `Available`, `Unavailable`; default `Available`; required |
| sfy24__PlannedEnd__c | Planned End | DateTime |  |
| sfy24__PlannedStart__c | Planned Start | DateTime |  |
| sfy24__Type__c | Type | Picklist | restricted; controlled by sfy24__MainType__c; values: `Failure`, `Maintenance`, `Power Outage`, `System Issues` |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
