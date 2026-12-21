# PlanningAllocationOperation__c (sfy24__PlanningAllocationOperation__c)

- App: scheduling
- Kind: Custom Object

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ScheduledFromOperationGrouping__c | Scheduled From Operation Grouping | Checkbox | default `false`; help: Set during operation grouping simulation commit. Unset when the grouping Batch or Queueable is finished. Use this in flows/triggers so Operation Grouping is no… |
| sfy24__ScheduledFromProductionOrder__c | Scheduled From Production Order | Checkbox | default `false`; help: Set during production order scheduling simulation commit. Unset when SchedMtoProdOrdersBatch is finished. Use this in flows/triggers so Production Order Schedu… |

## Child relationships

- sfy24__PlanningAllocationOperationRun__c.sfy24__PlanningAllocationOperation__c (relationship `sfy24__PlanningAllocationOperationRuns__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
