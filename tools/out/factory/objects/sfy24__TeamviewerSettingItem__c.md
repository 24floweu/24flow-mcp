# Team Cockpit Setting Item (sfy24__TeamviewerSettingItem__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Team Cockpit Setting Item Name (Text)

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__EnableScroll__c | Enable Scroll | Checkbox | default `false` |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__LoadMoreLinesCount__c | # Load More Lines | Number | precision 18, scale 0 |
| sfy24__Status__c | Status | Picklist | global value set `Operation_Routing_Status`; restricted; values: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`; required |
| sfy24__Teamviewer_Setting__c | Team Cockpit Setting | Lookup | Lookup → sfy24__TeamviewerSetting__c (relationship sfy24__Teamviewer_Setting__r; child relationship sfy24__Teamviewer_Setting_Items__r); required |
| sfy24__VisibleLinesCount__c | # Visible Lines | Number | precision 18, scale 0 |
| sfy24__Weight__c | Weight | Number | precision 18, scale 0; required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
