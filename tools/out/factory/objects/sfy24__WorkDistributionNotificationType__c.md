# Work Distribution Notification Type (sfy24__WorkDistributionNotificationType__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Notification Type Name (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__FilterQuery__c | Filter Query | LongTextArea | length 131072; help: e.g. for Incidents: Type__c = 'Escalation', or a SOQL WHERE clause fragment your integration uses to count/filter notifications. |
| sfy24__Icon__c | Icon | Text | length 255; help: Use Salesforce icon names with prefix, e.g. utility:warning or standard:incident |
| sfy24__Label__c | Label | Text | length 255; help: Label shown for this notification type (e.g. Escalation, New Incident). |
| sfy24__Severity__c | Severity | Picklist | restricted; values: `warning` (Warning), `danger` (Danger); default `warning`; help: Choose warning (e.g. triangle icon) or danger (e.g. error icon) for how this type is shown on the node. |
| sfy24__WorkDistributionChartSetting__c | Work Distribution Chart Setting | Lookup | Lookup → sfy24__WorkDistributionChartSetting__c (relationship sfy24__WorkDistributionChartSetting__r; child relationship sfy24__NotificationTypes__r); help: Work Distribution Chart Setting this notification type belongs to. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
