# OEE (sfy24__OEE__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: OEE Name (AutoNumber, format OEE-{00000})

## Fields (16)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualRunTime__c | Actual Run Time | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__Availability__c | Availability | Formula | formula (returns Percent); precision 18, scale 2; help: OEE KPI#1: Availability. Availability takes into account all events that stop planned production long enough where it makes sense to track a reason for being d… |
| sfy24__AvailableTime__c | Available Time | Number | precision 18, scale 0; help: Expressed in minutes. For example , for this operation the machine can run 1hr → 60 mins |
| sfy24__Color__c | Color | Text | length 128 |
| sfy24__EndDate__c | End Date | Date |  |
| sfy24__EquipmentAssignment__c | Equipment Assignment | MasterDetail | MD → sfy24__Equipment_Assignment__c (relationship sfy24__EquipmentAssignment__r; child relationship sfy24__OEE__r) |
| sfy24__GoodPartsCount__c | Good Parts Count | Number | precision 18, scale 0 |
| sfy24__IdealCycleTime__c | Ideal Cycle Time | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__OEE__c | OEE | Formula | formula (returns Percent); precision 18, scale 2; help: OEE = KPI(Availability)*KPI(Performance)*KPI(Quality) % |
| sfy24__Performance__c | Performance | Formula | formula (returns Percent); precision 18, scale 2; help: OEE KPI#2: Performance. Performance takes into account anything that causes the manufacturing process to run at less than the maximum possible speed when it is… |
| sfy24__PlannedRunTime__c | Planned Run Time | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__PlannedStops__c | Planned Stops | Number | precision 18, scale 0; help: Expressed in minutes. For example lunch break and shift change time. |
| sfy24__Quality__c | Quality | Formula | formula (returns Percent); precision 18, scale 2 |
| sfy24__StartDate__c | Start Date | DateTime |  |
| sfy24__TotalUnitsProduced__c | Total Units Produced | Number | precision 18, scale 0 |
| sfy24__UnplannedStops__c | Unplanned Stops | Number | precision 18, scale 0; help: Expressed in minutes. Unplanned stops during the available time. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
