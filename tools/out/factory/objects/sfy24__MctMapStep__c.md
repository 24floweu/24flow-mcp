# MCT Map Step (sfy24__MctMapStep__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: A step refers to an individual activity or operation that forms part of a sequence.
- Name field: Step Name (Text)

## Fields (15)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FilterInfo__c | Filter Step | LongTextArea | length 32768; help: Define which records are in this step. |
| sfy24__FilterInfoActualWorkTimeOverrule__c | Overrule Actual Work Time | LongTextArea | length 32768; help: Overrule the Actual Work Time to Calendar conversion for specific entries (e.g., setup), by setting conditions here. The conversion can be settled by using the… |
| sfy24__FilterInfoOneEndItemOverrule__c | Overrule One End-Item | LongTextArea | length 32768; help: Overrule the One End-Item Division logic for specific entries (e.g., setup), by setting conditions here. To calculate Touch Time, only the time to produce one… |
| sfy24__FilterInfoTouchTime__c | Define Touch Time | LongTextArea | length 32768; help: Touch Time Filter: indicates when a step record can be considered as Touch Time |
| sfy24__FilterInfoWaitingTime__c | Define Waiting Time | LongTextArea | length 32768; help: Waiting Time Filter: indicates when a step record is considered as Waiting Time |
| sfy24__OneEndItemDivisionField__c | One End-Item Division Field | Text | length 60; help: To calculate Touch Time, only the time to produce one end-item should be used, not the entire batch. Set a quantity field which value is used to divide with th… |
| sfy24__Sequence__c | Sequence | MasterDetail | MD → sfy24__MctMapSequence__c (relationship sfy24__Sequence__r; child relationship sfy24__MctMapSteps__r) |
| sfy24__StartField__c | Start Reference | Text | length 255; help: The field api name from which the starting value can be taken. |
| sfy24__StepNameFieldType__c | Type | Picklist | restricted; values: `reference`, `value`; default `reference`; help: Reference : choose a field from which the value of the step name must be taken. (e.g. Name from time entry) Value : hard code a name that this particular seque… |
| sfy24__StepNumber__c | Step Number | Number | precision 10, scale 0 |
| sfy24__StepRelationshipName__c | Step Relationship | Text | length 255; help: The relationship field (__r) between the sequence object and the step. E.g. Time Entry |
| sfy24__StepRelationshipObjectName__c | Step Relationship Object Name | Text | length 255; help: The type of the relationship field between the sequence object and the step. E.g. Time_Entry__c |
| sfy24__StopField__c | Stop Reference | Text | length 255; help: The field api name from which the stop value can be taken. |
| sfy24__WeeklyWorkingMinutesField__c | #WorkingMin./week Field | Text | length 255; help: MCT is in calendar time. The system can convert actual working time to calendar time by using the value of the step record set in the given 'Weekly Working Min… |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
