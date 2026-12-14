# Time Highlight (sfy24__TimeHighlight__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__End__c | End | DateTime | required; help: The end date/time of this highlight. |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Start__c | Start | DateTime | required; help: The start date/time of this highlight. |
| sfy24__TimeHighlightPreset__c | Time Highlight Preset | MasterDetail | MD → sfy24__TimeHighlightPreset__c (relationship sfy24__TimeHighlightPreset__r; child relationship sfy24__TimeHighlights__r); help: Link to a Time Highlight Preset. The Time Highlight Preset can contain multiple Time Highlights and can be linked to a dataset. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
