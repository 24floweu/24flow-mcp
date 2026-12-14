# Demo Resource Availability (sfy24__ResourceAvailability__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Demo Resource Avail Name (AutoNumber, format RA-{0})

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Demo_Resource_Availabilities__r); required |
| sfy24__EndDate__c | End Date | DateTime | required |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__IsWorking__c | Is Working | Checkbox | default `false` |
| sfy24__StartDate__c | Start Date | DateTime | required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
