---
name: checklist-context
description: Domain model and query rules for 24Checklist (namespace sfy24) - checklist templates, reusable checks, versions, and the runtime results that operators fill in. Use before answering any question about checklists, checks, check results, checklist completion, ranges, escalations or timers, e.g. "which checklists exist for operations", "show the checklist results of PO-0042", "what did I complete today", "which checks were out of range". Explains the TEXT related-record link (RelatedRecord__c is not a lookup) and the mandatory two-step query pattern. Load together with 24flow-context; pair with checklist-query for ready SOQL recipes.
---

# 24Checklist context

Read-only analysis through the Salesforce hosted MCP (`sobject-reads`). Follow the conventions of `24flow-context` (namespaced API names, period stated, `LIMIT 200` + `ORDER BY`, aggregates for totals, names instead of Ids, markdown tables). Resolve "me", user X or team X with `24flow-identity`.

Concepts, gotchas and key fields per object: [references/domain-model.md](references/domain-model.md). All objects: [references/object-catalog.md](references/object-catalog.md). For any field not in the domain model, describe the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`); never use a field you have not seen there.

## Two sides

| Side | Object | Meaning |
|---|---|---|
| Template | `sfy24__Checklist__c` | Versioned checklist definition for one object type |
| Template | `sfy24__Check__c` | Reusable check (question / measurement) |
| Template | `sfy24__ChecklistCheck__c` | Junction: check placed in a checklist (`Sort_Order__c`, `Predecessor__c`) |
| Template | `sfy24__Check_Escalation_Value__c` | Out-of-limit rule per check (condition + value or interval) |
| Template | `sfy24__Checklist_Filter_Rule__c` | Rules deciding on which records a checklist shows |
| Runtime | `sfy24__ChecklistResult__c` | One checklist instance for one record |
| Runtime | `sfy24__CheckResult__c` | One check answer inside a ChecklistResult |
| Legacy | `sfy24__Checklist_Data__c` | Old flat answer rows, migrated to the two result objects. Do not use for new data |

Events (`*__e`: completed, range breach, timer breach, update, check event) and settings (`Check_Settings__c`, `Checklists_Settings__c`, `X24Flow_Checklist_Setting__mdt`) are not queryable history. Breaches are derived from stored results (see checklist-query).

## Rules that prevent wrong answers

1. **Only active versions define "which checklists exist".** Filter `sfy24__Active__c = TRUE`. Add `sfy24__Published__c = TRUE` to exclude drafts. Old versions stay in the org because results reference them; for history questions include them.
2. **Version lineage:** every version points to the first version through `sfy24__Version_Source_Alpha__c` (null on the first version itself); `sfy24__Version_Source__c` is the direct predecessor; `sfy24__Version__c` is the number.
3. **Attachment to records:** `sfy24__Applicable_Object__c` holds the sObject API name as text (e.g. `sfy24__Operation__c`). `Checklist_Filter_Rule__c` rows narrow which records of that object get the checklist (`Filter_Apply__c` All / Any / Custom with `Filter_Logic__c`). Checklists usually target `sfy24__Operation__c`, `sfy24__ProductionOrder__c`, `sfy24__Equipment__c`, but any object is possible.
4. **`sfy24__ChecklistResult__c.sfy24__RelatedRecord__c` is a text Id, not a lookup.** No `RelatedRecord__r.Name`, no semi-join, no relationship traversal. Use the two-step pattern below.
5. **Completion:** a ChecklistResult is complete when `sfy24__Completed_On__c` is not null (set with `Completed_By__c` when the last check is confirmed). `sfy24__Finished__c` is deprecated; never rely on it. A check is answered when `sfy24__CheckResult__c.sfy24__Confirmed_On__c` is not null (`Confirmed_By__c` is the user).
6. **Values are text.** `CheckResult__c.Value__c` (255) and `Value_Long__c` (rich text) are strings, also for numeric checks. SOQL cannot compare them numerically: fetch the rows and compare in the answer (see out-of-range recipe).
7. A result row exists only once the checklist was generated for the record (on load, or triggered). "No result" does not mean "not required".

## Two-step pattern (target record -> results)

Step 1: find the Ids of the target record(s) by Name or by filter on the target object.

```sql
SELECT Id, Name FROM sfy24__ProductionOrder__c WHERE Name = 'PO-0042' LIMIT 200
```

Step 2: query results with the Ids as plain text.

```sql
SELECT Id, Name, sfy24__Checklist__r.Name, sfy24__Completed_On__c
FROM sfy24__ChecklistResult__c
WHERE sfy24__RelatedRecord__c IN ('a0B...','a0B...')
ORDER BY CreatedDate DESC LIMIT 200
```

- `RelatedRecord__c` stores the Id in the format the app wrote (usually 18 characters). If step 2 returns nothing, retry with the 15-character form of the same Ids before concluding there are no results.
- Keep the `IN` list at 200 Ids or fewer; split into batches otherwise.
- Wildcard names (`LIKE 'PO-004%'`) are fine in step 1; state how many records matched.
- Several parents (a production order and its operations): collect Ids of every level in step 1 (PO + `sfy24__Operation__c WHERE sfy24__Production_Order__c = ...`), then one step 2.

## Reverse pattern (results -> readable record names)

1. Group the distinct `RelatedRecord__c` values by their first 3 characters (key prefix). One prefix = one sObject.
2. Map prefix to object: take the `Applicable_Object__c` of the checklists in the result set (usually one to three objects) and query each candidate: `SELECT Id, Name FROM <object> WHERE Id IN (...)`. The object that returns rows owns that prefix. Standard prefixes: `001` Account, `003` Contact, `006` Opportunity, `500` Case.
3. Replace Ids with Names in the final table. If a record was deleted, show "(deleted record)" and keep the Id in a note.
4. Never show raw Ids as the main identifier.

## Ambiguity

Ask one batched question only when a name matches several records (two checklists named alike, a production order and an operation sharing a name) or the period is missing for a completion question. Otherwise answer and state the assumption.

## Related skills

- `checklist-query`: recipes for the common questions.
- `24flow-identity`: me / user X / team X.
- Factory objects (`sfy24__Operation__c`, `sfy24__ProductionOrder__c`, `sfy24__Equipment__c`, `sfy24__Team__c`): see the factory-context references.
