---
name: checklist-query
description: Ready-made SOQL recipes for 24Checklist questions via the read-only Salesforce MCP - which checklists exist for an object, checks of a checklist in order, checklist results of a record or production order, what a user completed or confirmed in a period, open or unfinished checklists (also per team), out-of-range values, timer breaches, completion rate and average completion time per checklist, check comments, version history. Use when the user asks "which checklists exist for operations", "show the checklist results of PO-0042", "what did I complete today", "which checks were out of range this week", "open checklists for team X", "completion rate per checklist". Requires checklist-context.
---

# 24Checklist queries

Load `checklist-context` first (model, Active-version rule, TEXT related-record gotcha) and follow `24flow-context` conventions. Resolve "me", user X, team X with `24flow-identity` before running a recipe.

## Workflow

1. Match the question to a recipe in `references/recipes.md` (use the **Ask like** lines). Read only that recipe.
2. Fill the `{placeholders}`. State the period in the answer (translate "today", "this week" into the SOQL date literal and say which one you used).
3. Questions about a record (PO-0042, an operation, a machine) always need the two-step pattern: find the record Ids first, then `sfy24__RelatedRecord__c IN (...)`. Never write `RelatedRecord__r`.
4. Run statements in order; each numbered statement may use the output of the previous one. Always keep `ORDER BY` and `LIMIT 200`; use aggregates for counts and rates, never count rows by hand from a capped list.
5. Resolve Ids in the output to names (reverse pattern in `checklist-context`). Present as a markdown table with the columns named in **Present as**, then one line of conclusion (counts, open items, worst offender).
6. If a result is empty, say what was searched (object, record, period, version filter) and the most likely reason (not generated yet, other period, older version) instead of only "no results".

## Rules

- Current data lives in `ChecklistResult__c` / `CheckResult__c`. Use `Checklist_Data__c` only when asked for pre-migration history.
- Open = `sfy24__Completed_On__c = null`. `Finished__c` is deprecated.
- Numeric values are text in `CheckResult__c.Value__c`: compare in the answer, not in SOQL.
- Read-only: never propose DML. Do not guess values of picklists beyond those in the generated references.
- Ask one batched question only for ambiguous names or a missing period on completion/breach questions.

## Recipe index

| # | Recipe |
|---|---|
| 1 | Active checklists per object |
| 2 | Checks of a checklist in order (with predecessor) |
| 3 | Results for a record (two-step) |
| 4 | Results for a production order including its operations |
| 5 | My completed checklists in a period |
| 6 | Checks I confirmed |
| 7 | Open (unfinished) checklist results |
| 8 | Open checklists for the operations of team X |
| 9 | Out-of-range values in a period |
| 10 | Timer breaches |
| 11 | Completion rate per checklist |
| 12 | Average completion time per checklist |
| 13 | Comments left on checks |
| 14 | Version history of a checklist |
| 15 | Escalation limits of a check or checklist |
| 16 | Filter rules of a checklist (where does it show) |
