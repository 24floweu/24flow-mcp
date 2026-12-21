# Employee__c (sfy24__Employee__c)

- App: scheduling
- Kind: Custom Object

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__WorkscheduleFridayMin__c | Workschedule Friday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the employee is working on Friday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleMondayMin__c | Workschedule Monday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the employee is working on Monday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSaturdayMin__c | Workschedule Saturday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the employee is working on Saturday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSundayMin__c | Workschedule Sunday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the employee is working on Sunday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleThursdayMin__c | Workschedule Thursday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the employee is working on Thursday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleTuesdayMin__c | Workschedule Tuesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the employee is working on Tuesday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleWednesdayMin__c | Workschedule Wednesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the employee is working on Wednesday. Used to calculate the Original Capacity. |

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
