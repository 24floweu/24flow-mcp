# Work Distribution Chart Node Positions (sfy24__WorkDistributionNodePositions__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Node Positions Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ContextKey__c | Context Key | Text | length 255; help: Enter the context key used to group node positions for a specific chart/view. Leave blank if this record should not be tied to a specific context. |
| sfy24__ExternalId__c | Developer Name | Text | length 255; externalId; unique |
| sfy24__NodePositionsJson__c | Node Positions Json | LongTextArea | length 131072; help: Provide valid JSON for node positions using an object keyed by node id, for example {"nodeId":{"x":120,"y":340}}. Coordinates must be numeric and total content… |
| sfy24__WorkDistributionChartSetting__c | Work Distribution Chart Setting | Lookup | Lookup → sfy24__WorkDistributionChartSetting__c (relationship sfy24__WorkDistributionChartSetting__r; child relationship sfy24__ChartNodePositions__r); required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
