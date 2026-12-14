# Team Cockpit Setting Flow (sfy24__TeamviewerSettingFlow__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Team Cockpit Setting Flow Name (AutoNumber, format TSI-{0000})

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__From_Status__c | From Status | Picklist | global value set `Operation_Routing_Status`; restricted; values: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`; required |
| sfy24__Release_Platform_Event__c | Release Platform Event | Checkbox | default `false` |
| sfy24__Release_Polca__c | Release Polca | Checkbox | default `false` |
| sfy24__Reserve_Polca__c | Reserve Polca | Checkbox | default `false` |
| sfy24__Teamviewer_Setting__c | Team Cockpit Setting | Lookup | Lookup → sfy24__TeamviewerSetting__c (relationship sfy24__Teamviewer_Setting__r; child relationship sfy24__Teamviewer_Setting_Flows__r); required |
| sfy24__To_Status__c | To Status | Picklist | global value set `Operation_Routing_Status`; restricted; values: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`; required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
