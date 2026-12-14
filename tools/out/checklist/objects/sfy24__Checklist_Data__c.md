# Checklist Data (sfy24__Checklist_Data__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Checklist Data Name (Text)

## Fields (21)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Check__c | Check | Lookup | Lookup → sfy24__Check__c (relationship sfy24__Check__r; child relationship sfy24__Checklists_Data__r) |
| sfy24__Check_Order__c | Check Order | Number | precision 18, scale 0 |
| sfy24__Check_Result__c | Check Result | Lookup | Lookup → sfy24__CheckResult__c (relationship sfy24__Check_Result__r; child relationship sfy24__Checklists_Data__r); help: Lookup field to Check Result it was migrated to. |
| sfy24__Check_type__c | Check type | Formula | formula (returns Text) |
| sfy24__Checklist__c | Checklist | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Checklist__r; child relationship sfy24__Checklists_Data__r) |
| sfy24__Checklist_Result__c | Checklist Result | Lookup | Lookup → sfy24__ChecklistResult__c (relationship sfy24__Checklist_Result__r; child relationship sfy24__Checklists_Data__r); help: Lookup field to Checklist Result it was migrated to. |
| sfy24__ChecklistCheck__c | ChecklistCheck | Lookup | Lookup → sfy24__ChecklistCheck__c (relationship sfy24__ChecklistCheck__r; child relationship sfy24__ChecklistsCheck_Data__r) |
| sfy24__Comment__c | Comment | LongTextArea | length 32768 |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Finished__c | Finished | DateTime |  |
| sfy24__Input__c | Input | LongTextArea | length 131072 |
| sfy24__Input_Amount__c | Input Amount | Number | precision 18, scale 2 |
| sfy24__Input_Boolean__c | Input Boolean | Checkbox | default `false` |
| sfy24__Input_Value__c | Input Value | Text | length 255 |
| sfy24__Range_From_Value__c | Range From Value | Number | precision 18, scale 2 |
| sfy24__Range_To_Value__c | Range To Value | Number | precision 18, scale 2 |
| sfy24__Related_Record__c | Related Record | Text | length 18 |
| sfy24__Timer__c | Timer | Checkbox | default `false` |
| sfy24__Timer_End__c | Timer End | DateTime |  |
| sfy24__Timer_Finished__c | Finish before | Checkbox | default `false` |
| sfy24__Timer_Start__c | Timer Start | DateTime |  |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
