# Demo Resource Capacity (sfy24__ResourceCapacity__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Demo Resource Capacity Name (AutoNumber, format RC-{0})

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Demo_Resource_Capacities__r); required |
| sfy24__Date__c | Date | Date | required |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique; help: Unique external key used to upsert or synchronize capacity rows from external systems. |
| sfy24__MaxCapacity__c | Max Capacity (s) | Number | precision 18, scale 0; help: Available (maximum) capacity for this resource on this day, expressed in seconds. |
| sfy24__UsedCapacity__c | Used Capacity (s) | Number | precision 18, scale 0; help: Used capacity for this resource on this day, expressed in seconds. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
