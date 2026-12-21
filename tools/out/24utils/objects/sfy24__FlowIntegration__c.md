# 24Utils Flow Integration (sfy24__FlowIntegration__c)

- App: 24utils
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Centralises the configuration of reusable Flow actions for 24Flow UI components. Each record defines how a Flow is presented (label, icon, color) and invoked.
- Name field: 24Utils Flow Integration Name (Text)

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Color__c | Color | Text | length 255; help: The color used for the background or accent color of the action's UI element. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The unique ID used for data synchronisation. |
| sfy24__FlowAPIName__c | Flow (API) Name | Text | length 255; help: Enter the exact API name of the target Flow. |
| sfy24__FlowType__c | Flow Type | Text | length 255; help: The ProcessType of the linked Flow (e.g. Flow or AutoLaunchedFlow). This field is automatically set on creation and update. |
| sfy24__Icon__c | Icon | Text | length 255; help: Enter an SLDS icon name (e.g., utility:settings) to display next to the action. Browse the SLDS 2 Icon Library within the Foundation and Icons section. |
| sfy24__Label__c | Label | Text | length 255; help: Enter the text label that users will see in the user interface. |
| sfy24__Namespace__c | Namespace | Text | length 255; help: Enter the namespace prefix if the Flow belongs to a managed package. |
| sfy24__Type__c | Type | Picklist | restricted; values: `Action`, `Indicator`, `Lock`; default `Action`; help: Action: button on the row. Indicator: icon in the serial number field, colored or grey/hidden per the filter flow; a click runs the flow (no flow: nothing happ… |

## Child relationships

- sfy24__FlowIntegrationLink__c.sfy24__FlowIntegration__c (relationship `sfy24__FlowIntegrationLinks__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
