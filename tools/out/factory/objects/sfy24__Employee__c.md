# Employee (sfy24__Employee__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Employee Name (Text)

## Fields (14)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CanStartParallelTimeEntries__c | Can Start Parallel Time Entries | Checkbox | default `false`; help: Enable this checkbox if this employee can start parallel time entries via the time registration component. |
| sfy24__CapacityRenewableDaily__c | Capacity Renewable Daily (min.) | Number | precision 12, scale 2; help: The number of minutes the employee is available in a day. This input is used as the theoretical renewable capacity for the planning resource. |
| sfy24__Color__c | Color | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select and assign a color to the employee. |
| sfy24__Contact__c | Contact | Lookup | Lookup → Contact (relationship sfy24__Contact__r; child relationship sfy24__Employees__r); help: Related contact record. Useful for creating calendar events. Set automatically when creating or updating employee data |
| sfy24__Email__c | Email | Email |  |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Firstname__c | Firstname | Text | length 128 |
| sfy24__Icon__c | Icon | TextArea |  |
| sfy24__ImageUrl__c | Image Url | Text | length 255; help: Url for the employee image. |
| sfy24__Initials__c | Initials | Text | length 8; help: Used for displaying when the user avatar is missing in employee overview. |
| sfy24__Lastname__c | Lastname | Text | length 128 |
| sfy24__Manager__c | Manager | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Manager__r; child relationship sfy24__Employees__r) |
| sfy24__Manager_External_Employee_Id__c | Manager External Employee Id | Text | length 128 |
| sfy24__User__c | User | Lookup | Lookup → User (relationship sfy24__User__r; child relationship sfy24__Employees__r); help: Salesforce user linked to the employee. |

## Child relationships

- sfy24__Employee__c.sfy24__Manager__c (relationship `sfy24__Employees__r`)
- sfy24__Employee_Skill_Assignment__c.sfy24__Employee__c (MD) (relationship `sfy24__Employee_Skill_Assignments__r`)
- sfy24__Employee_Training__c.sfy24__Employee__c (relationship `sfy24__Employee_Trainings__r`)
- sfy24__EmployeePlanning__c.sfy24__Employee__c (MD) (relationship `sfy24__EmployeePlanning__r`)
- sfy24__EmployeeTeam__c.sfy24__Employee__c (MD) (relationship `sfy24__EmployeesTeams__r`)
- sfy24__Operation_Employee__c.sfy24__Employee__c (relationship `sfy24__Operation_Employees__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Employee__c (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__OperationInputTrace__c.sfy24__Employee__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__PlanningAllocationOperationEmployee__c.sfy24__Employee__c (relationship `sfy24__Planning_Allocations_Operation_Employee__r`)
- sfy24__ProductionOrder__c.sfy24__Project_Manager__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__Team__c.sfy24__Team_Lead__c (relationship `sfy24__Teams__r`)
- sfy24__Time_Entry__c.sfy24__Employee__c (relationship `sfy24__Time_Entries__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
