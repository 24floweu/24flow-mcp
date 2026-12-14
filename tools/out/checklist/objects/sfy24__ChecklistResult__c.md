# Checklist Result (sfy24__ChecklistResult__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Checklist Result Name (AutoNumber, format CR-{00000})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Checklist__c | Checklist | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Checklist__r; child relationship sfy24__ChecklistResults__r) |
| sfy24__Checklist_Version__c | Checklist Version | Formula | formula (returns Number); precision 18, scale 0; help: Formula field that shows the checklist version of the related checklist. |
| sfy24__Comment__c | Comment | LongTextArea | length 32768; help: General comment left by the user at the end of the checklist. |
| sfy24__Completed_By__c | Completed By | Lookup | Lookup → User (relationship sfy24__Completed_By__r; child relationship sfy24__Checklist_Completed_By__r); help: Automatically generates the reference to the user who completed the checklist. |
| sfy24__Completed_On__c | Completed On | DateTime | help: Stores the exact date and time the checklist was completed on. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Finished__c | Deprecated: Finished | DateTime | help: Deprecated: use Completed On instead |
| sfy24__RelatedRecord__c | Related Record | Text | length 40; required |

## Child relationships

- sfy24__Checklist_Data__c.sfy24__Checklist_Result__c (relationship `sfy24__Checklists_Data__r`)
- sfy24__CheckResult__c.sfy24__ChecklistResult__c (MD) (relationship `sfy24__CheckResults__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
