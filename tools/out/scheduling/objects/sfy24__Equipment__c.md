# Equipment__c (sfy24__Equipment__c)

- App: scheduling
- Kind: Custom Object

## Fields (11)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CapacityRenewableDaily__c | Capacity Renewable Daily (min.) | Number | precision 10, scale 0; help: The number of minutes the Equipment/Machine is available for the team in a day. This input is used as the theoretical renewable capacity for the planning resou… |
| sfy24__GroupOpCapacityThreshold__c | Group Op. Capacity Threshold | Percent | precision 18, scale 0; help: The max percentage to which operations can be added for an equipment on a given day during the operation grouping. |
| sfy24__Schedule_Leading__c | Schedule Leading | Picklist | restricted; values: `Employee`, `Equipment`; help: The leading type determines the calc. of the original - and available capacity. Original capacity is calculated from the values set in Capa.Renew.Daily or the… |
| sfy24__SchedulingCapacityThreshold__c | Scheduling Capacity Threshold | Percent | precision 18, scale 0; help: The max percentage to which operations can be added for an equipment on a given day during the scheduling. |
| sfy24__WorkscheduleFridayMin__c | Workschedule Friday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the equipment is available on Friday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleMondayMin__c | Workschedule Monday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the equipment is available on Monday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSaturdayMin__c | Workschedule Saturday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the equipment is available on Saturday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSundayMin__c | Workschedule Sunday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the equipment is available on Sunday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleThursdayMin__c | Workschedule Thursday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the equipment is available on Thursday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleTuesdayMin__c | Workschedule Tuesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the equipment is available on Tuesday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleWednesdayMin__c | Workschedule Wednesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the equipment is available on Wednesday. Used to calculate the Original Capacity. |

## Child relationships

- sfy24__ClassificationRecordValues__c.sfy24__Equipment__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__Equipment_Assignment__c.sfy24__Equipment__c (relationship `sfy24__Asset_Assignments__r`)
- sfy24__EquipmentPlanning__c.sfy24__Equipment__c (MD) (relationship `sfy24__Equipment_Planning__r`)
- sfy24__Incident__c.sfy24__Equipment__c (relationship `sfy24__Incidents__r`)
- sfy24__Operation__c.sfy24__SchedMtoEquipment__c (relationship `sfy24__SchedMtoOperations__r`)
- sfy24__OverallEquipmentEfficiency__c.sfy24__Equipment__c (relationship `sfy24__OEE_Overall_Equipment_Effectiveness__r`)
- sfy24__PlanningAllocationOperation__c.sfy24__Equipment__c (relationship `sfy24__PlanningAllocationsOperationEquipment__r`)
- sfy24__SchedMtoEquipmentCapacity__c.sfy24__Equipment__c (MD) (relationship `sfy24__Equipment_Capacities__r`)
- sfy24__TeamEquipment__c.sfy24__Equipment__c (MD) (relationship `sfy24__TeamEquipments__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
