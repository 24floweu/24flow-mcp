# Work Distribution Chart Setting Action (sfy24__WorkDistributionChartSettingAction__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Color__c | Color | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select a color for the action button. |
| sfy24__ExternalId__c | Developer Name | Text | length 255; externalId; unique |
| sfy24__FilterInfo__c | Filter Info | LongTextArea | length 32768; help: JSON string of the filter for the action context. |
| sfy24__FlowName__c | Flow Name | Text | length 255; help: Enter the API name of the flow that should be triggered by this action. |
| sfy24__Icon__c | Icon | Text | length 255; help: Supports Salesforce icons. Names must include their prefixes, such as utility:add or standard:avatar |
| sfy24__Label__c | Label | Text | length 255; help: Enter the label that will be shown on this action's button. |
| sfy24__Order__c | Order | Number | precision 18, scale 0; help: Order of the actions. |
| sfy24__Type__c | Type | Picklist | restricted; values: `On node`, `Left hand corner`; default `On node`; help: Select where this action will be shown in the Work Distribution Chart. |
| sfy24__WorkDistributionChartSetting__c | Work Distribution Chart Setting | Lookup | Lookup → sfy24__WorkDistributionChartSetting__c (relationship sfy24__WorkDistributionChartSetting__r; child relationship sfy24__WorkDistributionChartSettingActions__r); help: Lookup to the related Work Distribution Chart Setting. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
