# UserPlanningSetting (sfy24__UserPlanningSettings__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: ReadWrite)
- Name field: Name (AutoNumber, format A-{0000})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DataSet__c | Dataset | Lookup | Lookup → sfy24__DataSet__c (relationship sfy24__DataSet__r; child relationship sfy24__UserPlanningSetting__r) |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__PinnedProjectsGantt__c | Pinned Projects Gantt | LongTextArea | length 3800; help: Ids of pinned projects in Gantt for the user/ dataset. Supports 100 selected projects |
| sfy24__SelectedDataSources__c | Selected Data Sources | LongTextArea | length 131072 |
| sfy24__SubscribeToLive__c | SubscribeToLive | Checkbox | default `false`; help: Subscribe to live updates |
| sfy24__Type__c | Type | Picklist | restricted; values: `GANTT`, `TIMELINE`, `CALENDAR`; required |
| sfy24__User__c | User | Text | length 40; externalId; unique |
| sfy24__UserId__c | UserId | Lookup | Lookup → User (relationship sfy24__UserId__r; child relationship sfy24__UserPlanningSettings__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
