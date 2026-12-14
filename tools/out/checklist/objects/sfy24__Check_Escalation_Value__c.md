# Check Escalation Value (sfy24__Check_Escalation_Value__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Check Escalation Name (Text)

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Check__c | Check | Lookup | Lookup → sfy24__Check__c (relationship sfy24__Check__r; child relationship sfy24__Check_Escalation_Values__r); required; help: The check this escalation rule applies to. |
| sfy24__Condition__c | Condition | Picklist | restricted; values: `Greater than`, `Less than`, `Equal`, `Outside an interval`, `Inside an interval`, `Greater or equal than`, `Less or equal than`; required; help: Relevant for Single Value: Greater than, Less than, Equal. Relevant for From / To: Outside an interval, Inside an interval, Greater or equal than, Less or equa… |
| sfy24__Error_Instructions__c | Error Instructions | LongTextArea | length 32768 |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Locked__c | Locked | Formula | formula (returns Text); help: Shows a lock icon if the related checklist version is locked and can't be changed. |
| sfy24__Locked_Value__c | Locked Value | Checkbox | default `false`; help: Contains the value that determines whether this record is locked or not. |
| sfy24__Range_From__c | From | Number | precision 18, scale 2; help: If the input falls outside the defined range, a Salesforce platform event is generated. In order to use the Range functionality, the Input Type in Check must b… |
| sfy24__Range_To__c | To | Number | precision 18, scale 2 |
| sfy24__Single_Value__c | Single Value | Number | precision 18, scale 2; help: Applicable if the condition is greater/less than or equal |

## Child relationships

(none)

## Validation rules

- Condition_Values_Not_Relevant_From_To (active): From or To value is not relevant for condition.
- Condition_Values_Not_Relevant_Single_Val (active): Single value is not relevant for condition.
- From_To_Must_be_filled_In (active): From & To values are required.
- Range_Validation (active): Range fields can only be used for the numeric input type.
- Single_Must_be_filled_in (active): Single value is required.

## Record types

(none)

## Field sets

(none)
