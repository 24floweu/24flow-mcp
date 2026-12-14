# Checklist Check (sfy24__ChecklistCheck__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (AutoNumber, format CC-{0000})

## Fields (11)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Check2__c | Check | Lookup | Lookup → sfy24__Check__c (relationship sfy24__Check2__r; child relationship sfy24__Checklist_Checks2__r) |
| sfy24__Checklist2__c | Checklist | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Checklist2__r; child relationship sfy24__Checklist_Checks2__r) |
| sfy24__Confirmed_By_Display__c | Confirmed By Display | Picklist | global value set `Confirmation_Metadata_Display`; restricted; values: `Inherit` (Inherit from checklist), `Show`, `Hide`; help: Inherit uses the checklist Show Confirmed By setting. Show or Hide forces display on or off for this check only. |
| sfy24__Confirmed_On_Display__c | Confirmed On Display | Picklist | global value set `Confirmation_Metadata_Display`; restricted; values: `Inherit` (Inherit from checklist), `Show`, `Hide`; help: Inherit uses the checklist Show Confirmed On setting. Show or Hide forces display on or off for this check only. |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Extra_Comment__c | Extra Comment | Checkbox | default `false` |
| sfy24__Locked__c | Locked | Formula | formula (returns Text); help: Shows a lock icon if the related checklist version is locked and can't be changed. |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__ChecklistCheck__c (relationship sfy24__Predecessor__r; child relationship sfy24__Checklist_Checks_Children__r); help: Set a predecessor checklist check number. The predecessor check must be completed before this check can be completed. |
| sfy24__Predecessor_Range_Value__c | Predecessor Range Value | Picklist | restricted; values: `In range`, `Out of range` |
| sfy24__Predecessor_Value__c | Predecessor Value | TextArea |  |
| sfy24__Sort_Order__c | Sort Order | Number | precision 3, scale 0; required; default `10`; help: Order of display in the generated checklist. |

## Child relationships

- sfy24__Checklist_Data__c.sfy24__ChecklistCheck__c (relationship `sfy24__ChecklistsCheck_Data__r`)
- sfy24__ChecklistCheck__c.sfy24__Predecessor__c (relationship `sfy24__Checklist_Checks_Children__r`)
- sfy24__CheckResult__c.sfy24__Checklist_Check__c (relationship `sfy24__Check_Results__r`)

## Validation rules

- Empty_Predecessor (active): Predecessor must be populated

## Record types

(none)

## Field sets

(none)
