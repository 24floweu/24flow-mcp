# 24PlannerUpdate (sfy24__X24PlannerUpdate__e)

- App: planning
- Kind: Platform Event
- Description: This Platform Event ensures real-time synchronization of data within your 24Planning session. Any changes made to the records will instantly update your 24Planning board. You can also trigger it through APEX or Flow.

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Action__c | Action | Text | length 20; required; default `'UPSERT'`; help: Type of action. Options: "UPSERT", "DELETE" |
| sfy24__ChangedIds__c | ChangedIds | LongTextArea | length 131072; help: To specify which records you want to update, provide their Ids(each Id should be separated by a comma). For example: a1R2z000000CY0TEAW, a1R2z000000CY0TEAZ |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
