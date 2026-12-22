---
name: capacity
description: Answers Schedule4MTO planning questions about people and team capacity - who is available on a team or day, absences of an employee or team (dates only, never the reason), team capacity load against required work (over 80 % or over capacity), planned shifts. Use for "who is available on team Welding this week", "is John available tomorrow", "who of my team is absent next week", "who is absent today", "is Assembly overloaded", "which teams are over capacity".
---

# Schedule4MTO capacity

Who can work when, and how loaded the teams are: Employee Planning (planned shifts and absences) and team capacity from Schedule4MTO. Team members, skills and trainings are in `teams-skills`; hours actually worked in `timesheets`; what the planner shows per resource in `planned-work`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [schedule4mto](../../shared/products/schedule4mto/overview.md) and its [fields](../../shared/products/schedule4mto/fields.md). Expected hours: [expected-hours.md](../../shared/expected-hours.md). Absences: [absences.md](../../shared/absences.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

## Rules

1. **Planning periods are an overlap.** Employee Planning records have `PlannedStart__c` and `PlannedEnd__c`; an absence can span several days. Use `PlannedStart__c < {periodEnd} AND PlannedEnd__c > {periodStart}` with explicit boundaries. Never filter on `Date__c` (usually empty).
2. **Types, never shown.** `Type__c = 'DEFAULT'` is planned work; `Type__c IN ('VACATION','SICKNESS','OTHER')` are absences. Use the type only in `WHERE`: never select it and never say whether an absence is sickness, vacation or other ([absences.md](../../shared/absences.md)). Do not filter on `MainType__c`.
3. **Four states for availability:** available, partly available (absence covers part of the period, say which part), not available (absence covers the whole period), not planned (no record). Never report "not planned" as available, and never call someone available outside the times of a planned (`DEFAULT`) record, not even "available in the morning" next to an absence.
4. **Default period.** "This week" for availability and absences, the next 14 days for capacity load. State it.
5. **Absences have several sources.** Employee Planning, `sfy24__Time_Off__c` where it exists (free-text type and status), and company days off (`sfy24__Company_Time_Off__c`). Say which source answered. `sfy24__Time_Off__c` is missing in newer 24Factory versions: try it **once per conversation**; after `INVALID_TYPE` skip it for the rest of the conversation and mention it only once.
6. **Team capacity needs Schedule4MTO.** If `sfy24__SchedMtoTeamCapacity__c` does not exist, say so ([org-capability.md](../../shared/org-capability.md)) and offer planned hours from Employee Planning instead.
7. **Changing planning is not possible.** "John called in sick", "plan Maria on Friday": show the current planning of that person and period so the planner can change it in 24Flow ([read-only.md](../../shared/read-only.md)).

## Picking a recipe

| Question | Recipe |
|---|---|
| who is available, is X available | 1 |
| absences, sick, on leave, vacation (dates only) | 2 |
| team overloaded, capacity load, over capacity | 3 |
