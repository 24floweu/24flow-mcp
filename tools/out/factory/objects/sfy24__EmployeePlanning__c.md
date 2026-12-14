# Employee Planning (sfy24__EmployeePlanning__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Contains employee schedules, including work shifts, leave periods, and tracks actual worked hours in the "Actuals" section.
- Name field: Employee Planning Name (AutoNumber, format EM-{0000000})

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualEnd__c | Actual End | DateTime | help: The actual end time of the employee (eg. clocked end time) |
| sfy24__ActualStart__c | Actual Start | DateTime | help: The actual start time of the employee (eg. clocked start time) |
| sfy24__Color__c | Color | Text | length 40; default `"#E53F2C"` |
| sfy24__ColorText__c | Color Text | Text | length 40; default `"#000000"` |
| sfy24__Date__c | Date | Date |  |
| sfy24__DurationMinutes__c | Duration Minutes | Number | precision 18, scale 0 |
| sfy24__Employee__c | Employee | MasterDetail | MD → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__EmployeePlanning__r) |
| sfy24__EmployeeTeam__c | Employee Team | Lookup | Lookup → sfy24__EmployeeTeam__c (relationship sfy24__EmployeeTeam__r; child relationship sfy24__EmployeePlanning__r); help: The team assignment to which the employee planning record is assigned. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__PlannedEnd__c | Planned End | DateTime | help: Planned end time of the employee, the expected end time. |
| sfy24__PlannedStart__c | Planned Start | DateTime | help: Planned start time of the employee, the expected start time. |
| sfy24__Status__c | Status | Text | length 255 |
| sfy24__Type__c | Type | Picklist | restricted; values: `DEFAULT` (Default), `VACATION` (Vacation), `SICKNESS` (Sickness), `OTHER` (Other); help: Type of the planning: default = worked, ... |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
