# 24Checklist domain model

Meaning, relations and key fields. All API names carry the `sfy24__` prefix except standard fields (`Name`, `Id`, `CreatedDate`). Full object list: [object-catalog.md](object-catalog.md). For any field not listed here, describe the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`). "rel" = relationship name for dot paths.

## Template side

### sfy24__Checklist__c (versioned definition)

| Field | Type | Meaning |
|---|---|---|
| `Name`, `sfy24__ChecklistRef__c` | Text | name; reference key (required) |
| `sfy24__Applicable_Object__c` | TextArea | API name of the sObject the checklist is shown on (required; `=` filter works) |
| `sfy24__Generate__c` | Picklist | `On Load` (results created on page load), `When Triggered` (Apex/Flow); blank on old rows = On Load |
| `sfy24__Confirmation_Mode__c` | Picklist | `Individual check`, `Complete checklist` (no predecessors) |
| `sfy24__Active__c`, `sfy24__Published__c` | Checkbox | active version; published (not draft) |
| `sfy24__Version__c` | Number | version number |
| `sfy24__Version_Source__c` → Checklist (rel `sfy24__Version_Source__r`) | Lookup | direct predecessor version |
| `sfy24__Version_Source_Alpha__c` → Checklist (rel `sfy24__Version_Source_Alpha__r`) | Lookup | first version of the lineage; null on the first version itself |
| `sfy24__Filter_Apply__c` | Picklist | `All` (AND), `Any` (OR), `Custom`; `sfy24__Filter_Logic__c` e.g. `1 AND (2 OR 3)` |
| `sfy24__Sort_Order__c` | Number | display order between checklists |
| `Allow_Comment__c`, `Require_Comment__c`, `Allow_Undo_Confirm__c`, `Create_New_Instances__c`, `Show_All_Instances__c`, `Show_Confirmed_By__c`, `Show_Confirmed_On__c`, `Show_Progress_Indicator__c` | Checkbox | behaviour flags (all `sfy24__`) |
| `sfy24__Launch_Event_When__c` | Picklist | `Checklist Completed` |
| Children | | `sfy24__Checklist_Checks2__r`, `sfy24__Checklist_Filter_Rules__r`, `sfy24__ChecklistResults__r`, `sfy24__Checklist_Versions__r` |

### sfy24__Checklist_Filter_Rule__c

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Checklist__c` → Checklist (rel `sfy24__Checklist__r`) | Lookup | owner |
| `sfy24__Rule_Row__c` | Number | row number used in custom logic |
| `sfy24__Field__c` | TextArea | API name of the tested field |
| `sfy24__Operator__c` | Picklist | `Equal To`, `Not Equal To`, `Contains`, `Does not Contain`, `In`, `Not In`, `Is Null`, `Is not Null`, `Starts With`, `Greater Than`, `Less or Equal`, `Greater or Equal` |
| `sfy24__Value_Field__c`, `sfy24__Input__c` | Picklist, TextArea | `Value` or `Field`; the value or field API name |
| `sfy24__Lookup_field__c` | Text | link to a related object |

### sfy24__Check__c (reusable question)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Type__c` | Picklist | `Free Input` (answer on the result), `Update Field` (written to `Applicable_Field__c` on `Applicable_Object__c`), `Update Related List Records` |
| `sfy24__Free_Input_Type__c` | Picklist | `Boolean` (label Checkbox), `Input Field` (Text), `Rich Text`, `Select List` (Picklist; values in `PicklistValues__c`, one per line), `Numeric` (`NumericInputDecimals__c`), `Date`, `Date/Time` |
| `sfy24__Range_From__c`, `sfy24__Range_To__c` | Number | numeric limits; real escalation rules are in Check_Escalation_Value__c |
| `sfy24__InputRequired__c`, `AllowComment__c`, `RequireComment__c`, `Upload_File__c` | Checkbox | input flags |
| `sfy24__Launch_Event_When__c` | Picklist | `Check Generated`, `Check Confirmed` |
| `sfy24__Show_Timer__c`, `sfy24__Timer_Type__c` | Checkbox, Picklist | timer shown; `Countdown`, `Count Up` |
| `sfy24__Treshold_Timer__c` | Number | minutes within which a value must be given |
| `sfy24__LaunchTimer__c` | Picklist | `Immediately`, `PredecessorConfirmation` |
| `sfy24__BehaviorTresholdTimer__c` | Picklist | `DisableInputExceeded`, `EnableInputExceeded` |
| `sfy24__TimebreachEvent__c` | Checkbox | publish platform event when exceeded |
| `sfy24__Published_Status__c` | Picklist | `Published`, `Draft` (`Published__c` is a formula) |

### sfy24__ChecklistCheck__c (junction, name `CC-0000`)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Checklist2__c` → Checklist (rel `sfy24__Checklist2__r`) | Lookup | the checklist |
| `sfy24__Check2__c` → Check (rel `sfy24__Check2__r`) | Lookup | the check |
| `sfy24__Sort_Order__c` | Number | display order (required) |
| `sfy24__Predecessor__c` → ChecklistCheck (rel `sfy24__Predecessor__r`) | Lookup | must be confirmed first |
| `sfy24__Predecessor_Range_Value__c` | Picklist | `In range`, `Out of range`: condition on predecessor's answer |
| `sfy24__Predecessor_Value__c` | TextArea | condition on predecessor's value |
| `sfy24__Extra_Comment__c` | Checkbox | extra comment field |
| `sfy24__Confirmed_By_Display__c`, `sfy24__Confirmed_On_Display__c` | Picklist | `Inherit`, `Show`, `Hide` |

### sfy24__Check_Escalation_Value__c (breach rule per check)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Check__c` → Check (rel `sfy24__Check__r`, child `sfy24__Check_Escalation_Values__r`) | Lookup | required |
| `sfy24__Condition__c` | Picklist | `Greater than`, `Less than`, `Equal`, `Outside an interval`, `Inside an interval`, `Greater or equal than`, `Less or equal than` |
| `sfy24__Single_Value__c` | Number | for single-value conditions |
| `sfy24__Range_From__c`, `sfy24__Range_To__c` | Number | for interval conditions |
| `sfy24__Error_Instructions__c` | LongTextArea | what the operator must do on a breach |

The rule is the **breach condition**; a range-breach event fires when it is true for the entered number.

| Condition | Breach when value |
|---|---|
| Greater than / Greater or equal than | > / >= Single_Value |
| Less than / Less or equal than | < / <= Single_Value |
| Equal | = Single_Value |
| Inside an interval | >= From and <= To |
| Outside an interval | <= From or >= To (as implemented) |

## Versioning

- A new version clones checklist, filter rules, checklist checks (with predecessors) and escalation values; `Version__c` = highest in lineage + 1.
- Lineage of checklist X: rows where `Id = alphaId OR Version_Source_Alpha__c = alphaId`, with `alphaId = X.Version_Source_Alpha__c` or X's own Id when null.
- Publishing sets `Published__c = true` and activates the version, deactivating the previous one: at most one `Active__c = TRUE` per lineage.
- With version management off (`Version_Management__c` in `X24Flow_Checklist_Setting__mdt` / `Checklists_Settings__c`) `Published__c` may stay false. If "published and active" returns nothing, retry with `Active__c = TRUE` only and say so.
- Results keep pointing to the version they were generated from.

## Runtime side

### sfy24__ChecklistResult__c (name `CR-00000`)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__Checklist__c` → Checklist (rel `sfy24__Checklist__r`, child `sfy24__ChecklistResults__r`) | Lookup | version used |
| `sfy24__Checklist_Version__c` | Formula (Number) | version number |
| `sfy24__RelatedRecord__c` | Text (required) | **text Id** of the target record, not a lookup |
| `sfy24__Completed_On__c` | DateTime | null = open |
| `sfy24__Completed_By__c` → User (rel `sfy24__Completed_By__r`) | Lookup | who completed |
| `sfy24__Comment__c` | LongTextArea | general comment |
| `sfy24__Finished__c` | DateTime | deprecated, do not use |

Several instances per record are possible when `Create_New_Instances__c` is on.

### sfy24__CheckResult__c (name `CHECK-RES-00000`; access follows the parent)

| Field | Type | Meaning |
|---|---|---|
| `sfy24__ChecklistResult__c` → ChecklistResult (rel `sfy24__ChecklistResult__r`, child `sfy24__CheckResults__r`) | Master-detail | parent |
| `sfy24__Check__c` → Check (rel `sfy24__Check__r`) | Master-detail | the check |
| `sfy24__Checklist_Check__c` → ChecklistCheck (rel `sfy24__Checklist_Check__r`) | Lookup | order and predecessor source |
| `sfy24__Check_Order__c` | Number | order |
| `sfy24__Value__c` | Text (255) | answer as text, also for numbers |
| `sfy24__Value_Long__c` | Html | long answer |
| `sfy24__Comment__c` | LongTextArea | comment |
| `sfy24__Confirmed_On__c` | DateTime | null = not yet answered |
| `sfy24__Confirmed_By__c` → User (rel `sfy24__Confirmed_By__r`) | Lookup | who answered |
| `sfy24__TimerStart__c`, `sfy24__TimerEnd__c`, `sfy24__TimerFinished__c` | DateTime, DateTime, Checkbox | `TimerEnd__c` = start + `Treshold_Timer__c` minutes |

### sfy24__Checklist_Data__c (legacy)

Flat pre-migration rows (`Input_Value__c`, `Input_Amount__c`, `Input_Boolean__c`, `Related_Record__c`, timers). Migrated into ChecklistResult / CheckResult (`Checklist_Result__c`, `Check_Result__c` point to the migrated rows). Use only for pre-migration history.

## Platform events (not stored)

`Checklist_Completed__e`, `Checklist_Range_Breach__e`, `Checklist_Timer_Breach__e`, `Checklist_Update__e`, `Check_Event__e` cannot be queried. Reconstruct a breach from the stored CheckResult plus escalation rules or timer fields.

## Relations at a glance

```
Checklist__c 1-n ChecklistCheck__c n-1 Check__c 1-n Check_Escalation_Value__c
Checklist__c 1-n Checklist_Filter_Rule__c
Checklist__c 1-n ChecklistResult__c 1-n CheckResult__c n-1 Check__c
CheckResult__c n-1 ChecklistCheck__c
ChecklistResult__c.RelatedRecord__c  --text Id-->  any record (Operation, ProductionOrder, Equipment, ...)
```
