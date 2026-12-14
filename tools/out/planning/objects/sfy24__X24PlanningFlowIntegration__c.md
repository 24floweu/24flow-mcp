# Flow Integration (sfy24__X24PlanningFlowIntegration__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Flow Integration Name (Text)

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ButtonIcon__c | Button Icon | Text | length 255; help: Search for an icon at (fontawesome.com/icons) and copy the part after 'fa-' (only the free icons are supported). |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FlowName__c | Flow API Name | Text | length 255; required; help: API name of the Salesforce Flow |
| sfy24__Namespace__c | Namespace | Text | length 40; help: Namespace of the Salesforce Flow. If the Flow does not have a namespace, leave empty. |
| sfy24__Order__c | Order | Number | precision 18, scale 0; required; default `0`; help: The integrations are ordered from high to low |
| sfy24__Triggers__c | Triggers | MultiselectPicklist | restricted; controlled by sfy24__Type__c; values: `EVENT` (Event/ Unplanned Modal), `EVENT_MENU` (Event (Right click)), `UNPLANNED_EVENT_MENU` (Unplanned Event (Right click)), `UNPLANNED_TOOLBAR` (Unplanned Toolbar), `TOP_TOOLBAR` (Top Toolbar), `BOTTOM_TOOLBAR` (Bottom Toolbar), `GANTT_LEFT_PANE` (Gantt Left Pane); help: Should the integration be accessible via a right-click menu on events or unplanned events, or should it be placed in the top toolbar, unplanned events toolbar,… |
| sfy24__Type__c | Type | Picklist | restricted; values: `ACTION` (Action), `RULE` (Rule (Before Save)), `POST-PROCESS` (Post-Process (after save)), `TRANSFORM` (Transform); required; help: Action: Trigger screen flows. Use the variable eventIds as an input in your flow to retrieve the IDs of the selected events in 24Planning. When events are sele… |
| sfy24__UpdateOnComplete__c | Refresh Events On Complete | Checkbox | default `false`; help: Trigger a refresh of 24Planning events upon the completion of the flow execution. If the flow includes the variable eventIdsToUpdate, 24Planning will refresh t… |

## Child relationships

- sfy24__X24PlanningFlowIntegrationLink__c.sfy24__FlowIntegration__c (MD) (relationship `sfy24__FlowIntegrationLinks__r`)

## Validation rules

- triggerIsRequired (active): Triggers are required for type action

## Record types

(none)

## Field sets

(none)
