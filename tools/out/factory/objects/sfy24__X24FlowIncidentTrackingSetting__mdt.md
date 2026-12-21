# 24Flow Incident Tracking Setting (sfy24__X24FlowIncidentTrackingSetting__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: This custom metadata type allows to configure and customize the behavior of the incident tracking component and its flow.

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Default_Open_Incidents_View__c | Default Open Incidents View | Checkbox | default `false`; help: This sets the default value for the open incidents toggle on the component. When checked, the open incidents table will be displayed by default. |
| sfy24__Default_Production_Order_History_View__c | Default Production Order History View | Checkbox | default `false`; help: This sets the default value for the history view toggle on the component. When checked, the toggle will automatically be set to Production Order History View w… |
| sfy24__Default_Team_For_Open_Incidents__c | Default Team for Open Incidents | Text | length 255; help: Enter the Team External Id to display open incidents for that team. Required when Mode is set to "Open Incidents". |
| sfy24__Enable_Open_Incidents_View__c | Enable Open Incidents View | Checkbox | default `true`; help: The open incidents view is controlled by the Mode field. Set Mode to "Open Incidents" to display open incidents for the configured default team, or "Incident T… |
| sfy24__Mode__c | Mode | Picklist | restricted; values: `Incident Tracking`, `Open Incidents`; default `Incident Tracking`; help: Select the mode for the incident tracking flow. "Incident Tracking" shows incidents for the selected operation or production order. "Open Incidents" displays o… |
| sfy24__Register_Button_Color__c | Register Button Color | Text | length 255; help: Using HSL values for colors is recommended. |
| sfy24__Register_Button_Label_Color__c | Register Button Label Color | Text | length 255; help: The label text is found under custom labels for incident tracking register button. |
| sfy24__Register_Button_Size__c | Register Button Size | Text | length 255; help: Currently supports small, medium or large. |
| sfy24__Status_Filter__c | Status Filter | Text | length 255; help: Enter one or more status values separated by commas (e.g., "New, Ongoing, Escalated"). Use "All" or leave blank to show all statuses. |
| sfy24__View_History_Button_Color__c | View History Button Color | Text | length 255; help: Using HSL values for colors is recommended. |
| sfy24__View_History_Button_Label_Color__c | View History Button Label Color | Text | length 255; help: The label text is found under custom labels for view history button. |
| sfy24__View_History_Button_Size__c | View History Button Size | Text | length 255; help: Currently supports small, medium or large. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
