# Planning Resource Requirement (sfy24__Planning_Resource_Requirement__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: A resource requirement is a resource required to execute a planning record id from the linked execution mode. E.g. Job A can have Execution Mode A1 with a duration of 4 hours if there are 2 resource requirements set for respective employee 1 and employee 2.
- Name field: Number (AutoNumber, format PRR-{0})

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__GroupCapacity__c | Group Capacity | Number | precision 18, scale 0 |
| sfy24__GroupName__c | Group Name | Text | length 255 |
| sfy24__Planning_Execution_Mode__c | Planning Execution Mode | MasterDetail | MD → sfy24__PlanningExecutionMode__c (relationship sfy24__Planning_Execution_Mode__r; child relationship sfy24__Planning_Resource_Requirements__r) |
| sfy24__Requirement__c | Requirement | Number | precision 6, scale 0; help: The required time of the resource. |
| sfy24__ResourceObjectName__c | Resource Object Name | Text | length 40; required; help: The technical name of the Object that reflects the Resource Record Id. E.g. for an Employee this can be sfy24__Employee__c. |
| sfy24__ResourceRecordId__c | Resource Record Id | Text | length 18; help: The record id of the resource that is allocated to the execution mode. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
