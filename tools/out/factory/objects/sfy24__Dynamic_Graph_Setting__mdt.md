# Dynamic Graph Setting (sfy24__Dynamic_Graph_Setting__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: Settings for adjusting the view for the Dynamic Graphs

## Fields (20)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ControllerOverride__c | Controller Override | Text | length 255; help: Dynamic controller used to retrieve the accompanying data for this graph |
| sfy24__DataBackgroundColor__c | Data Backgroundcolor | Text | length 255; help: Set the background color for the resources shown on the graph. Hex color code can be used for example: #000000 |
| sfy24__DataLabel__c | Data Label | Text | length 255; help: Set the label for the resources that are shown on the graph |
| sfy24__DisplayLegend__c | Display Legend | Checkbox | default `true`; help: Use this to enable or disable the legends on this graph |
| sfy24__GraphTitle__c | Graph Title | Text | length 255; help: Set the title shown at the top of the graph |
| sfy24__GraphType__c | Graph Type | Text | length 255; default `"bar"`; help: Enter the chart type to define how your data is displayed, currently supports: bar or horizontalBar |
| sfy24__Height__c | Height | Number | precision 3, scale 0; help: Height scale for the chart area. The value is multiplied by 14 to get a fixed pixel height on the graph (for example, 25 becomes 350 px, 30 becomes 420 px). Do… |
| sfy24__IconName__c | Icon Name | Text | length 255; help: Icon name to display on the graph card |
| sfy24__LiveRefresh__c | Live Refresh | Checkbox | default `true`; help: If checked, this component will subscribe to the platform event broker to receive updates via message channels. |
| sfy24__OffsetEnd__c | Offset End | Number | precision 18, scale 2; help: Set the offset number used to define the ending of an annotations on the x-axis, range [-0.5;0.5], for example: 0.4 |
| sfy24__OffsetStart__c | Offset Start | Number | precision 18, scale 2; help: Set the offset number used to define the ending of an annotations on the x-axis, range [-0.5;0.5], for example: -0.4 |
| sfy24__PlatformEvent__c | Platform Event | Text | length 255; help: Set the api name of the platform event, when the event is published the graph will reload |
| sfy24__RefreshInterval__c | Refresh Interval | Number | precision 5, scale 0; help: Number of seconds between each automatic graph refresh. The minimum allowed value is 30. Leave the field blank or set it to 0 to disable automatic refresh. |
| sfy24__ResourceExternalId__c | Resource External Id | Text | length 255 |
| sfy24__XGridlines__c | Vertical Gridlines | Checkbox | default `true`; help: Use this to enable or disable the gridlines in vertical direction. |
| sfy24__XLabel__c | X Label | Text | length 255; help: Set the label for the resources on x-axis |
| sfy24__YGridlines__c | Horizontal Gridlines | Checkbox | default `true`; help: Use this to enable or disable gridlines in horizontal direction. |
| sfy24__YLabel__c | Y Label | Text | length 255; help: Set the label for the resources on y-axis |
| sfy24__YMax__c | Y Max | Number | precision 18, scale 0; help: Set the maximum y-axis number for this graph |
| sfy24__YMin__c | Y Min | Number | precision 18, scale 0; help: Set the minimum y-axis for this graph |

## Child relationships

(none)

## Validation rules

- Invalid_Refresh_Interval (active): Refresh Interval can be blank or zero, but if specified, it must be at least 30 seconds.

## Record types

(none)

## Field sets

(none)
