# Team Capacity (sfy24__SchedMtoTeamCapacity__c)

- App: scheduling
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Set via SchedMtoCapacityTeamDailyBatch.
- Name field: Name (Text)

## Fields (17)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Available_Capacity__c | Available Capacity | Number | precision 18, scale 0; default `0`; help: The sum of capacity available in the team (e.g. taking time offs into account) given the time window. |
| sfy24__Capacity__c | Capacity % | Formula | formula (returns Percent); precision 18, scale 0 |
| sfy24__Capacity_Simulation__c | Capacity Simulation % | Formula | formula (returns Percent); precision 18, scale 0 |
| sfy24__Date__c | Date | Date | help: The date of the period. For day, it is the day itself, for week it is set to the first day of the respective week. |
| sfy24__Date_End_Week__c | Date End Week | Formula | formula (returns Date); help: Useful for 24planning in case week capacity. |
| sfy24__Exclude_Weekends__c | Exclude Weekends | Checkbox | default `false` |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__Original_Capacity__c | Original Capacity | Number | precision 18, scale 0; default `0`; help: The sum of the theoretical team capacity (so without time offs) in the given window. |
| sfy24__ParentTeamCapacity__c | Team Capacity Header | Lookup | Lookup → sfy24__SchedMtoTeamCapacity__c (relationship sfy24__ParentTeamCapacity__r; child relationship sfy24__ChildTeamCapacities__r); help: Link to the capacity of which the current capacity is part. |
| sfy24__Planning24_Color__c | 24Planning Color | Formula | formula (returns Text); help: Background Color for 24planning. |
| sfy24__Planning24_Color_Text__c | 24Planning Color Text | Formula | formula (returns Text); help: The color of the text of the event in 24planning. |
| sfy24__Planning24_Name__c | 24Planning Name | Formula | formula (returns Text); help: Event Name in 24Planning |
| sfy24__Required_Capacity__c | Required Capacity | Number | precision 18, scale 0; default `0`; help: The sum of all time required for the operation scheduled in the given window. |
| sfy24__Required_Capacity_Simulation__c | Required Capacity Simulation | Number | precision 18, scale 0; default `0`; help: The sum of all time required including simulation production orders for the operation scheduled in the given window. (note that this field is a placeholder at… |
| sfy24__Schedule_Setting__c | Schedule Setting | Text | length 255; help: Setting name to be used from custom meta data 24Flow - Schedule4MTO - Settings. |
| sfy24__Team__c | Team | MasterDetail | MD → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__Team_Capacities__r) |
| sfy24__Type__c | Type | Picklist | restricted; values: `Day`, `Week`; help: Period window. |

## Child relationships

- sfy24__SchedMtoOperationCapa__c.sfy24__Team_Capacity__c (relationship `sfy24__OperationCapacityCalculations__r`)
- sfy24__SchedMtoTeamCapacity__c.sfy24__ParentTeamCapacity__c (relationship `sfy24__ChildTeamCapacities__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
