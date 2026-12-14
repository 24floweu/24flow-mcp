# Check Result (sfy24__CheckResult__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Check Result Name (AutoNumber, format CHECK-RES-{00000})

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Check__c | Check | MasterDetail | MD → sfy24__Check__c (relationship sfy24__Check__r; child relationship sfy24__CheckResults__r) |
| sfy24__Check_Order__c | Check Order | Number | precision 18, scale 0 |
| sfy24__Checklist_Check__c | Checklist Check | Lookup | Lookup → sfy24__ChecklistCheck__c (relationship sfy24__Checklist_Check__r; child relationship sfy24__Check_Results__r); help: Checklist Check that links the check result with the check and checklist |
| sfy24__ChecklistResult__c | Checklist Result | MasterDetail | MD → sfy24__ChecklistResult__c (relationship sfy24__ChecklistResult__r; child relationship sfy24__CheckResults__r) |
| sfy24__Comment__c | Comment | LongTextArea | length 32768 |
| sfy24__Confirmed_By__c | Confirmed By | Lookup | Lookup → User (relationship sfy24__Confirmed_By__r; child relationship sfy24__Check_Confirmed_By__r); help: Automatically generated reference to the user who confirmed the check. |
| sfy24__Confirmed_On__c | Confirmed On | DateTime | help: Stores the exact date and time the check was confirmed on. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__TimerEnd__c | Timer End | DateTime |  |
| sfy24__TimerFinished__c | Timer Finished | Checkbox | default `false` |
| sfy24__TimerStart__c | Timer Start | DateTime |  |
| sfy24__Value__c | Value | Text | length 255 |
| sfy24__Value_Long__c | Value (Long) | Html | length 32768; help: Long-form value for this check result when the check uses Rich Text or requires more than 255 characters. |

## Child relationships

- sfy24__Checklist_Data__c.sfy24__Check_Result__c (relationship `sfy24__Checklists_Data__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
