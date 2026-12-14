# Data Source Display Segment (sfy24__DataSourceDisplaySegment__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Display Segment Name (AutoNumber, format DDS-{00000})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DataSource__c | Data Source | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__DataSource__r; child relationship sfy24__DataSourceDisplaySegments__r) |
| sfy24__DeveloperName__c | Developer Name | Text | length 128; externalId; unique |
| sfy24__DisplayType__c | Display Type | Picklist | restricted; values: `EVENT_RENDER` (Event Render), `EVENT_TOOLTIP` (Event Tooltip); default `EVENT_RENDER`; required |
| sfy24__DynamicField__c | Dynamic Field | Lookup | Lookup → sfy24__DynamicField__c (relationship sfy24__DynamicField__r; child relationship sfy24__DisplaySegments__r); required |
| sfy24__EventRenderLine__c | Event Render Line | Picklist | restricted; values: `TITLE` (Title), `SUBTITLE` (Subtitle) |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__HideLabel__c | Hide Label | Checkbox | default `false` |
| sfy24__LabelOverride__c | Label Override | Text | length 255 |
| sfy24__Order__c | Order | Number | precision 18, scale 0; required; default `0` |
| sfy24__Separator__c | Separator | Text | length 10; default `"·"` |

## Child relationships

(none)

## Validation rules

- EventRenderLine_Blank_For_Tooltip (active): Event Render Line must be blank when Display Type is Event Tooltip.
- EventRenderLine_Required (active): Event Render Line is required when Display Type is Event Render.

## Record types

(none)

## Field sets

(none)
