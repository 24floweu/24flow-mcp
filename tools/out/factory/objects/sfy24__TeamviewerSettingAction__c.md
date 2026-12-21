# Team Cockpit Setting Action (sfy24__TeamviewerSettingAction__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActionPlacement__c | Placement | Picklist | restricted; values: `header` (Header action), `row` (Row action), `both` (Both); default `both`; help: Header action shows in the column header; row action shows per row; both shows in both places. |
| sfy24__Color__c | Color | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select a color for the action button. |
| sfy24__Filter_Info__c | Filter Info | LongTextArea | length 32768; help: JSON string of the filter show on Team Cockpit. |
| sfy24__Flow_Name__c | Flow Name | Text | length 255; help: Enter the name of the flow that should be triggered by this action. |
| sfy24__Icon__c | Icon | Text | length 255; help: Supports Salesforce icons. Names must include their prefixes, such as utility:add or standard:avatar |
| sfy24__Label__c | Label | Text | length 255; help: Enter the label that will be shown on this action's button. |
| sfy24__Order__c | Order | Number | precision 18, scale 0; help: Order of the actions. |
| sfy24__Status__c | Status | Picklist | global value set `Operation_Routing_Status`; restricted; values: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`; help: Select the Status for which the defined action should be available for. |
| sfy24__Teamviewer_Setting__c | Team Cockpit Setting | Lookup | Lookup → sfy24__TeamviewerSetting__c (relationship sfy24__Teamviewer_Setting__r; child relationship sfy24__Teamviewer_Setting_Actions__r); help: Lookup to the related Team Cockpit Setting. |
| sfy24__Type__c | Type | Text | length 255; help: This value is automatically assigned depending on the view type selected in the related setting. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
