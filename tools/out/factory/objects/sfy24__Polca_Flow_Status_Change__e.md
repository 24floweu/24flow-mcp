# Operation Routing Status Change (sfy24__Polca_Flow_Status_Change__e)

- App: factory
- Kind: Platform Event
- Description: Triggered for anything that is related to a Operation Routing change. (also workorder that is released/finished)

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CanClaimCapacityNew__c | CanClaimCapacityNew | Checkbox | default `false` |
| sfy24__CanClaimCapacityOld__c | CanClaimCapacityOld | Checkbox | default `false` |
| sfy24__CanReleaseCapacityNew__c | CanReleaseCapacityNew | Checkbox | default `false` |
| sfy24__CanReleaseCapacityOld__c | CanReleaseCapacityOld | Checkbox | default `false` |
| sfy24__polcaFlowId__c | polcaFlowId | Text | length 18; required |
| sfy24__projectId__c | projectId | Text | length 18 |
| sfy24__statusNew__c | statusNew | Text | length 36 |
| sfy24__statusOld__c | statusOld | Text | length 36 |
| sfy24__TeamDevNameFrom__c | TeamDevNameFrom | Text | length 255 |
| sfy24__TeamDevNameTo__c | TeamDevNameTo | Text | length 255 |
| sfy24__TeamNameFrom__c | TeamNameFrom | Text | length 40 |
| sfy24__TeamNameTo__c | TeamNameTo | Text | length 40 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
