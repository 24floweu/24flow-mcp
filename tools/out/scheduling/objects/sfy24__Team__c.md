# Team__c (sfy24__Team__c)

- App: scheduling
- Kind: Custom Object

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CalculatedWorkload__c | Calculated Workload | Number | precision 18, scale 0 |
| sfy24__ScheduleLeading__c | Schedule Leading | Picklist | restricted; values: `Team`, `Employee`, `Equipment`; help: The leading type determines the calc. of the original - and available capacity. Original capacity is calculated from the values set in Capa.Renew.Daily or the… |
| sfy24__WorkloadDays__c | Workload Days | Number | precision 18, scale 0 |
| sfy24__WorkscheduleFridayMin__c | Workschedule Friday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Friday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleMondayMin__c | Workschedule Monday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Monday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSaturdayMin__c | Workschedule Saturday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the team is available on Saturday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSundayMin__c | Workschedule Sunday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the team is available on Sunday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleThursdayMin__c | Workschedule Thursday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Thursday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleTuesdayMin__c | Workschedule Tuesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Tuesday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleWednesdayMin__c | Workschedule Wednesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Wednesday. Used to calculate the Original Capacity. |

## Child relationships

- sfy24__EmployeeTeam__c.sfy24__Team__c (MD) (relationship `sfy24__EmployeesTeams__r`)
- sfy24__Incident__c.sfy24__FromTeam__c (relationship `sfy24__IncidentsCreatedByTeam__r`)
- sfy24__Incident__c.sfy24__ToTeam__c (relationship `sfy24__IncidentsEscalatedToTeam__r`)
- sfy24__Operation__c.sfy24__Team__c (relationship `sfy24__Operations__r`)
- sfy24__Operation_Employee__c.sfy24__Team__c (relationship `sfy24__Operation_Employees__r`)
- sfy24__Operation_Routing__c.sfy24__From__c (relationship `sfy24__Operation_Routing_From__r`)
- sfy24__Operation_Routing__c.sfy24__To__c (relationship `sfy24__Operation_Routing_To__r`)
- sfy24__Operation_Type__c.sfy24__Team__c (relationship `sfy24__Operation_Types__r`)
- sfy24__PlanningAllocationOperation__c.sfy24__Team__c (relationship `sfy24__PlanningAllocationsOperationTeam__r`)
- sfy24__POLCA_Paired_Cell__c.sfy24__From__c (relationship `sfy24__POLCA_Paired_Cell_from__r`)
- sfy24__POLCA_Paired_Cell__c.sfy24__To__c (MD) (relationship `sfy24__POLCA_Paired_Cells_To__r`)
- sfy24__ProductionOrderOperationTypeAssign__c.sfy24__Team__c (relationship `sfy24__ProductionOrderOperationType_Assignments__r`)
- sfy24__SchedMtoTeamCapacity__c.sfy24__Team__c (MD) (relationship `sfy24__Team_Capacities__r`)
- sfy24__Team__c.sfy24__Parent_Team__c (relationship `sfy24__ChildTeams__r`)
- sfy24__TeamEquipment__c.sfy24__Team__c (MD) (relationship `sfy24__TeamEquipments__r`)
- sfy24__TeamPlanning__c.sfy24__Team__c (MD) (relationship `sfy24__Team_Plannings__r`)
- sfy24__TeamSkill__c.sfy24__Team__c (MD) (relationship `sfy24__TeamSkills__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
