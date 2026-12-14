# Employee Team (sfy24__EmployeeTeam__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Use this object if employees can be assigned to multiple teams. (Note that it is also possible to assign an employee directly to a team via the Team field on the Employee record.)
- Name field: Number (AutoNumber, format ET-{0})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CapacityRenewableDaily__c | Capacity Renewable Daily (min.) | Number | precision 10, scale 0; help: The number of minutes the employee is available for the team in a day. This input is used as the theoretical renewable capacity for the planning resource. |
| sfy24__Employee__c | Employee | MasterDetail | MD → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__EmployeesTeams__r) |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__Team__c | Team | MasterDetail | MD → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__EmployeesTeams__r) |

## Child relationships

- sfy24__EmployeePlanning__c.sfy24__EmployeeTeam__c (relationship `sfy24__EmployeePlanning__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
