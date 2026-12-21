# Schedule Rebounce (sfy24__ScheduleRebounce__e)

- App: scheduling
- Kind: Platform Event
- Description: Fired when schedule rebounce occurs: first operation start was in the past, Schedule Rebounce enabled, and operations were re-planned forward from today.

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ProductionOrderId__c | Production Order Id | Text | length 255; help: Id of the production order that was rebounced (re-planned forward from today). |
| sfy24__ProductionOrderIds__c | Production Order Ids | LongTextArea | length 131072; help: Comma-separated production order IDs that were rebounced (re-planned forward from today). |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
