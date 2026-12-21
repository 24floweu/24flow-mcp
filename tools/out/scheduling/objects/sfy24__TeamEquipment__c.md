# TeamEquipment__c (sfy24__TeamEquipment__c)

- App: scheduling
- Kind: Custom Object

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CapacityRenewableDaily__c | Capacity Renewable Daily (min.) | Number | precision 10, scale 0; help: The number of minutes the Equipment/Machine is available for the team in a day. This input is used as the theoretical renewable capacity for the planning resou… |
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__WorkscheduleFridayMin__c | Workschedule Friday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Friday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleMondayMin__c | Workschedule Monday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Monday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSaturdayMin__c | Workschedule Saturday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the team is available on Saturday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleSundayMin__c | Workschedule Sunday (min.) | Number | precision 4, scale 0; default `0`; help: The amount of minutes the team is available on Sunday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleThursdayMin__c | Workschedule Thursday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Thursday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleTuesdayMin__c | Workschedule Tuesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Tuesday. Used to calculate the Original Capacity. |
| sfy24__WorkscheduleWednesdayMin__c | Workschedule Wednesday (min.) | Number | precision 4, scale 0; default `480`; help: The amount of minutes the team is available on Wednesday. Used to calculate the Original Capacity. |

## Child relationships

- sfy24__EmployeePlanning__c.sfy24__Team_Equipment__c (relationship `sfy24__Employee_Planning__r`)
- sfy24__OverallEquipmentEfficiency__c.sfy24__Team_Equipment__c (relationship `sfy24__OEE_Overall_Equipment_Effectiveness__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
