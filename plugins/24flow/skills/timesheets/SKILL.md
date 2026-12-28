---
name: timesheets
description: Answers time registration questions for 24Factory (sfy24__Time_Entry__c) and checks timesheets - hours per employee, team, production order, operation or activity, who is clocked in now, forgotten running entries, missing registrations, entries without operation, quantity completed, and a timesheet check against planning (missing days, wrong hours, hours without planning, overlaps, open entries, days ready to approve). Use for "my hours this week", "hours of Jan Peeters last month per order", "who is clocked in on Assembly", "who hasn't registered time today", "check the timesheets of team Welding last week", "timesheet errors", "which days can I approve".
---

# Timesheets

Time registrations of 24Factory: one row of `sfy24__Time_Entry__c` is one clock-in/clock-out, called a "time registration", "timesheet" or "time entry". Absences and availability are in `capacity`; KPIs such as utilisation in `reports`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md). Expected hours: [expected-hours.md](../../shared/expected-hours.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

## Rules

1. **Default period is `THIS_WEEK`.** If the user gives no period, use it and say so ("Showing this week, Mon 7 - Sun 13 Dec"). Map phrases to date literals: today `TODAY`, yesterday `YESTERDAY`, this/last week explicit Monday to Sunday boundaries ([soql-conventions.md](../../shared/soql-conventions.md)), this/last month `THIS_MONTH`/`LAST_MONTH`, last 7 days `LAST_N_DAYS:7`, this year `THIS_YEAR`. Filter on `sfy24__Start__c`. A range is `sfy24__Start__c >= 2026-12-01T00:00:00Z AND sfy24__Start__c < 2026-12-08T00:00:00Z`.
2. **Running entries have `sfy24__Stop__c = NULL`.** They are clocked in right now (or forgotten). The duration formulas treat the empty Stop as zero and return a huge negative number for them. Every query that sums or shows duration adds `sfy24__Stop__c != NULL`; list running entries separately and compute elapsed time from `Start__c` yourself.
3. **Duration = `sfy24__DurationMinutes__c`** (minutes) or `sfy24__Duration_Hours__c` (hours). Never subtract timestamps in the query. Present hours with 2 decimals (`h:mm` for short lists); convert minutes / 60.
4. **Parallel entries.** An employee with `sfy24__CanStartParallelTimeEntries__c = true` may have several running or overlapping entries. Summed hours can then exceed clock time. When totals per day exceed 24 h or the employee flag is true, mention that overlapping entries are included.
5. **`sfy24__Confirm__c` ("Completed")** on an entry means the employee reported the operation as finished at that stop. It is not an approval or payroll lock. Do not describe unconfirmed entries as pending approval.
6. **Team of an entry** has two definitions (work team via operation, home team via `EmployeeTeam__c`). Default to the work team for operation-centric questions ("hours on Welding operations") and the home team for people-centric questions ("hours of the Welding team", "who of Welding did not register"). State the one used.
7. **Missing fields.** `sfy24__Operation__c` and `sfy24__ProductionOrder__c` may be null. Group labels for null become "(no operation)" / "(no production order)".
8. **Privacy of scope.** The connector runs as the user: if rows of colleagues are missing, say the user may only see entries shared with them rather than concluding nobody registered.
9. **Expected hours and absences.** For "should have worked", missing days, overtime: [expected-hours.md](../../shared/expected-hours.md) (planning, then work schedule, then capacity; absences and company days off count as 0). Absence lists themselves are `capacity` recipe 2.

## Answer format

Answer as in [replies.md](../../shared/replies.md). Lead with total hours and the scope ("Jan Peeters, last month: 142.50 h"). Show running entries separately. One insight line only when evident (largest consumer, running entries still open, days without registration). Do not ask about the period.
