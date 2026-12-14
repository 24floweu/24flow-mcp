# Time Activity Preset Junction (sfy24__TimeActivityPresets__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Time Activity Preset Name (AutoNumber, format A-{0000})

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__TimeActivity__c | Time Activity | MasterDetail | MD → sfy24__Time_Activity__c (relationship sfy24__TimeActivity__r; child relationship sfy24__TimeActivityPresets__r) |
| sfy24__TimeActivityPreset__c | Time Activity Preset | MasterDetail | MD → sfy24__TimeActivityPreset__c (relationship sfy24__TimeActivityPreset__r; child relationship sfy24__TimeActivityPresets__r) |

## Child relationships

- sfy24__TimeActivityPreset__c.sfy24__DefaultOption__c (relationship `sfy24__TimeActivityDefaultUption__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
