---
name: factory-time
description: Answers time registration questions for 24Factory from sfy24__Time_Entry__c - hours per employee, team, production order, operation or activity, who is clocked in now, missing registrations, entries without operation, quantity completed, and time off. Use for "show my time registrations this week", "hours of Jan Peeters last month per production order", "who is clocked in on team Assembly", "who has not registered time today", "timesheet of PO-0042", "my overtime", "vacation of my team".
---

# 24Factory time registrations

A "time registration", "timesheet" or "time entry" is one row of `sfy24__Time_Entry__c`. Follow `24flow-context` for conventions. Resolve "me", a person or a team with `24flow-identity` to `{employeeId}` / `{teamId}` first; field meanings and gotchas are in `factory-context`.

Recipes with SOQL, presentation and notes: [references/recipes.md](references/recipes.md). Pick the closest recipe, substitute inputs, run it, present the result. The first line `-- fields: <objects>` inside each SQL block is a maintainer comment: drop it before running the query.

## Rules

1. **Default period is `THIS_WEEK`.** If the user gives no period, use it and say so ("Showing this week, Mon 7 - Sun 13 Dec"). Map phrases to date literals: today `TODAY`, yesterday `YESTERDAY`, this/last week `THIS_WEEK`/`LAST_WEEK`, this/last month `THIS_MONTH`/`LAST_MONTH`, last 7 days `LAST_N_DAYS:7`, this year `THIS_YEAR`. Filter on `sfy24__Start__c`. A range is `sfy24__Start__c >= 2026-12-01T00:00:00Z AND sfy24__Start__c < 2026-12-08T00:00:00Z`.
2. **Running entries have `sfy24__Stop__c = NULL`.** They are clocked in right now (or forgotten). The duration formulas treat the empty Stop as zero and return a huge negative number for them. Every query that sums or shows duration adds `sfy24__Stop__c != NULL`; list running entries separately and compute elapsed time from `Start__c` yourself.
3. **Duration = `sfy24__DurationMinutes__c`** (minutes) or `sfy24__Duration_Hours__c` (hours). Never subtract timestamps in the query. Present hours with 2 decimals (`h:mm` for short lists); convert minutes / 60.
4. **Parallel entries.** An employee with `sfy24__CanStartParallelTimeEntries__c = true` may have several running or overlapping entries. Summed hours can then exceed clock time. When totals per day exceed 24 h or the employee flag is true, mention that overlapping entries are included.
5. **`sfy24__Confirm__c` ("Completed")** on an entry means the employee reported the operation as finished at that stop. It is not an approval or payroll lock. Do not describe unconfirmed entries as pending approval.
6. **Team of an entry** has two definitions (work team via operation, home team via `EmployeeTeam__c`). Default to the work team for operation-centric questions ("hours on Welding operations") and the home team for people-centric questions ("hours of the Welding team", "who of Welding did not register"). State the one used.
7. **Missing fields.** `sfy24__Operation__c` and `sfy24__ProductionOrder__c` may be null. Group labels for null become "(no operation)" / "(no production order)".
8. **Privacy of scope.** The connector runs as the user: if rows of colleagues are missing, say the user may only see entries shared with them rather than concluding nobody registered.
9. **Time off** comes from `sfy24__Time_Off__c` (`Type__c`, `Status__c` are free text) plus `sfy24__EmployeePlanning__c` (VACATION, SICKNESS) and `sfy24__Company_Time_Off__c` (company-wide days). Check actual values before filtering on text.

## Answer format

- Lead with the answer: total hours and the scope ("Jan Peeters, last month: 142.5 h").
- Then a markdown table, sorted most relevant first (newest first for lists, largest first for totals), with a Total row. Units in column headers (`Hours`, `Qty`).
- Use names: employee, operation subject, PO name, activity name. Never show Ids.
- Lists: `ORDER BY sfy24__Start__c DESC LIMIT 200`; if exactly 200 rows return, say the list is cut and offer to narrow the period.
- Totals: use aggregate SOQL (`SUM`, `GROUP BY`), do not add up listed rows yourself.
- End with one line of insight (largest consumer, running entries still open, days without registration) only when it is evident from the data.
- Ask a question only when a person or team name matches several records (`24flow-identity` handles it). Do not ask about the period.
