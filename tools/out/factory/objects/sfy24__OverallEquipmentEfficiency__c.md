# OEE (Overall Equipment Effectiveness) (sfy24__OverallEquipmentEfficiency__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: OEE (Overall Equipment Effectiveness) Name (Text)

## Fields (19)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualRunTime__c | Actual Run Time | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__Availability__c | Availability | Formula | formula (returns Percent); precision 18, scale 2; help: OEE KPI#1: Availability. Availability takes into account all events that stop planned production long enough where it makes sense to track a reason for being d… |
| sfy24__AvailableTime__c | Available Time | Number | precision 18, scale 2; default `0` |
| sfy24__Color__c | Color | Text | length 128 |
| sfy24__EndDate__c | End Date | DateTime |  |
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__OEE_Overall_Equipment_Effectiveness__r) |
| sfy24__EquipmentAssignment__c | Equipment Assignment | Lookup | Lookup → sfy24__Equipment_Assignment__c (relationship sfy24__EquipmentAssignment__r; child relationship sfy24__OEE_Overall_Equipment_Effectiveness__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__GoodPartsCount__c | Good Parts Count | Number | precision 18, scale 2; default `0` |
| sfy24__IdealCycleTime__c | Ideal Cycle Time | Number | precision 18, scale 2; default `0` |
| sfy24__OEE__c | OEE | Formula | formula (returns Percent); precision 18, scale 2; help: OEE = KPI(Availability)*KPI(Performance)*KPI(Quality) % |
| sfy24__Performance__c | Performance | Formula | formula (returns Percent); precision 18, scale 2; help: OEE KPI#2: Performance. Performance takes into account anything that causes the manufacturing process to run at less than the maximum possible speed when it is… |
| sfy24__PlannedRunTime__c | Planned Run Time | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__PlannedStops__c | Planned Stops | Number | precision 18, scale 2; default `0`; help: Expressed in minutes. For example lunch break and shift change time. |
| sfy24__Quality__c | Quality | Formula | formula (returns Percent); precision 18, scale 2 |
| sfy24__StartDate__c | Start Date | DateTime |  |
| sfy24__Team_Equipment__c | Team Equipment | Lookup | Lookup → sfy24__TeamEquipment__c (relationship sfy24__Team_Equipment__r; child relationship sfy24__OEE_Overall_Equipment_Effectiveness__r) |
| sfy24__TotalUnitsProduced__c | Total Units Produced | Number | precision 18, scale 2; default `0` |
| sfy24__UnplannedStops__c | Unplanned Stops | Number | precision 18, scale 2; default `0` |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
