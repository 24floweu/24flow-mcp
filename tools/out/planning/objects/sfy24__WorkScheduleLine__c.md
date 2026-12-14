# Work Schedule Line (sfy24__WorkScheduleLine__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Work Schedule Name (AutoNumber, format WSL-{0000})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__EndDate__c | End Date | Date | help: Applicable if the work schedule line is not recurrent. |
| sfy24__EndHour__c | End Hour | Time |  |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__IsRecurrent__c | Is Recurrent | Checkbox | default `false`; help: Enabled: the work schedule is recurrent. |
| sfy24__IsWorking__c | Is Working | Checkbox | default `false`; help: Enabled: the work schedule is working time. Disabled: the work schedule is non working time (e.g. fixed recurring holiday or time off). |
| sfy24__RecurrentEndDay__c | Recurrent End Day | Picklist | restricted; values: `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday`, `weekday` (Weekday), `weekend` (Weekend day) |
| sfy24__RecurrentStartDay__c | Recurrent Start Day | Picklist | restricted; values: `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday`, `weekday` (Weekday), `weekend` (Weekend day) |
| sfy24__StartDate__c | Start Date | Date | help: Applicable if the work schedule line is not recurrent. |
| sfy24__StartHour__c | Start Hour | Time |  |
| sfy24__WorkSchedule__c | Work Schedule | MasterDetail | MD → sfy24__WorkSchedule__c (relationship sfy24__WorkSchedule__r; child relationship sfy24__WorkScheduleLines__r); help: Link to the Work Schedule. A work schedule can have one or more Work Schedule Lines. |

## Child relationships

(none)

## Validation rules

- EndDateBeforeStartDate (active): The end date must be greater or equals to the start date
- Not_recurrent (active): The start date and end date are required if you don't mark the line as recurrent
- Recurrent (active): The recurrent start and recurrent end fields are required when you mark the line as recurrent

## Record types

(none)

## Field sets

(none)
