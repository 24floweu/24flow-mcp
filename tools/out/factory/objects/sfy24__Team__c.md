# Team (sfy24__Team__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Team Name (Text)

## Fields (20)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CapacityExpected__c | Capacity: Expected | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityExpectedHigh__c | Capacity: Expected - High (orange) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityExpectedNormal__c | Capacity: Expected - Normal (green) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInBuffer__c | Capacity: In Buffer | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInBufferHigh__c | Capacity: In Buffer - High (orange) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInBufferNormal__c | Capacity: In Buffer - Normal (green) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInProcess__c | Capacity: In Process | Number | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInProcessHigh__c | Capacity: In Process - High (orange) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityInProcessNormal__c | Capacity: In Process - Normal (green) | Percent | precision 5, scale 2; help: Input for Workload Visualisation. |
| sfy24__CapacityRenewableDaily__c | Capacity Renewable Daily (min.) | Number | precision 10, scale 0; help: The number of minutes the team is available in a day. This input is used as the theoretical renewable capacity for the planning resource. |
| sfy24__Category__c | Category | Picklist | global value set `Team_Category`; restricted; values: `Cell`, `Cluster`, `Resource` |
| sfy24__Color__c | Color | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Color attributed to the team. Used in several visualisation across 24Flow. |
| sfy24__DeveloperName__c | Developer Name | Text | length 255; externalId; unique |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Icon__c | Icon | Text | length 255 |
| sfy24__isBookable__c | isBookable | Checkbox | default `true` |
| sfy24__Parent_Team__c | Parent Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Parent_Team__r; child relationship sfy24__ChildTeams__r) |
| sfy24__Sequence__c | Sequence | Number | precision 5, scale 0; help: Lower values appear first when teams are sorted by sequence. Optional; leave blank if order does not matter. |
| sfy24__Team_Lead__c | Team lead | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Team_Lead__r; child relationship sfy24__Teams__r) |
| sfy24__TextColor__c | Text Color | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Text color attributed to the team. Used in several visualisation across 24Flow. |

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
