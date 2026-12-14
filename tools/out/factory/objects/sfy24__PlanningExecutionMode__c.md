# Planning Execution Mode (sfy24__PlanningExecutionMode__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: An execution mode serves as an input for a planning engine and reflects a certain duration to get a task e.g. a production order operation done using a given a set of resources. You can have multiple execution modes for a task. The planning engine will choose the best one given availability and weight attributed to the execution mode. F.e. You would prefer the execution mode with internal resourc…
- Name field: Execution Mode (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Duration__c | Duration | Number | precision 18, scale 0; help: The total time it takes to finish the job/operation/task for this particular execution mode. E.g. Lead time of the operation. |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__PlanningObjectName__c | Planning Object | Text | length 128; help: The technical name of the object to which the planning execution mode refers to. This is for example the Operation of the production order and is then called s… |
| sfy24__PlanningRecordId__c | Planning Record Id | Text | length 18; help: The record id of the planning object to which this execution mode refers to. |
| sfy24__WeightOfMode__c | Weight Of Mode | Number | precision 6, scale 0; help: The weight of the execution mode the planning algorithm must take into account compared to other modes that represent the same planning record id. A higher wei… |

## Child relationships

- sfy24__Planning_Resource_Requirement__c.sfy24__Planning_Execution_Mode__c (MD) (relationship `sfy24__Planning_Resource_Requirements__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
