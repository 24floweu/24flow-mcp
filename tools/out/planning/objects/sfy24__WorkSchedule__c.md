# Work Schedule (sfy24__WorkSchedule__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Work Schedule Name (Text)

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__MarkUnspecifiedAsWorking__c | Mark unspecified as working | Checkbox | default `false` |

## Child relationships

- Account.sfy24__WorkSchedule__c (relationship `sfy24__Accounts__r`)
- Contact.sfy24__Work_Schedule__c (relationship `sfy24__Contacts__r`)
- sfy24__DataSource__c.sfy24__DefaultWorkSchedule__c (relationship `sfy24__DefaultForDataSources__r`)
- sfy24__WorkScheduleLine__c.sfy24__WorkSchedule__c (MD) (relationship `sfy24__WorkScheduleLines__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
