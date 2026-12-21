# 24Utils Flow Integration Link (sfy24__FlowIntegrationLink__c)

- App: 24utils
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Acts as a bridge on the 24Utils Flow Integration, allowing different packages to extend or override the base object behaviour.
- Name field: 24Utils Flow Integration Link Name (AutoNumber, format FIL-{00000})

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Color__c | Color | Text | length 255; help: Enter a color to override the Flow Integration color. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The unique ID used for data synchronisation. |
| sfy24__FilterBehavior__c | Filter Behavior | Picklist | restricted; values: `Hide`, `Disable`; default `Hide`; help: What happens when the filter flow returns allowed = false (or has not answered yet). Hide removes the button or indicator icon. Disable shows the button greyed… |
| sfy24__FilterFlow__c | Filter Flow | Text | length 255; help: Advanced: API name of an autolaunched flow that decides on which rows this action is available. Input and output: serialNumbers (collection of SerialNumberHier… |
| sfy24__FlowIntegration__c | 24Utils Flow Integration | Lookup | Lookup → sfy24__FlowIntegration__c (relationship sfy24__FlowIntegration__r; child relationship sfy24__FlowIntegrationLinks__r); help: Lookup link to the 24Utils Flow Integration record that defines the core Flow parameters. |
| sfy24__Icon__c | Icon | Text | length 255; help: Enter an SLDS icon name (e.g., utility:settings) to override the Flow Integration icon. Browse the SLDS 2 Icon Library within the Foundation and Icons section. |
| sfy24__Label__c | Label | Text | length 255; help: Enter a custom text label to override the Flow Integration label. |
| sfy24__Order__c | Order | Number | precision 18, scale 0; help: Enter a number to determine the display order of this action (lower numbers appear first). |
| sfy24__RefreshOnComplete__c | Refresh on Complete | Checkbox | default `false`; help: Check to automatically refresh the UI page when this Flow action finishes. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
