---
name: reports
description: Builds aggregated 24Factory reports with aggregate SOQL - hours per employee per week or per team per month, actual versus estimated hours per production order, utilisation of a team against expected hours, throughput per team, output quantity, PO lead time, on-time delivery rate, scrap by reason or operation, scrap rate, OEE per machine, activity mix, backlog hours, productivity of a team or of the user themselves. Never scores or ranks named employees. Use for "hours per team per month", "on-time delivery this quarter", "utilisation of my team", "scrap by reason", "OEE per machine", "throughput per week". For "how are we doing" across topics use team-status.
---

# Factory reports

Totals, trends, ratios and KPIs over 24Factory data, built with aggregate SOQL (`SUM`, `COUNT`, `AVG`, `GROUP BY`) and presented as a table with a short insight. Row-level lists are in `timesheets` and `production-orders`; incident counts in `incidents-equipment`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md). Capacity for utilisation: [expected-hours.md](../../shared/expected-hours.md). People: [people.md](../../shared/people.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

## How to build a report

1. **Pick the measure and the grain.** Measure examples: minutes (`sfy24__DurationMinutes__c`), quantity (`sfy24__Quantity_Completed__c`), count. Grain: team, PO, operation, activity, machine, day, week, month; employee only for raw hours, or for the user themselves. State both in the headline.
2. **Choose the period.** Default `THIS_WEEK` for time questions (say so); for KPIs over time ask nothing and use `LAST_N_MONTHS:3` for trends, `THIS_MONTH` or `LAST_MONTH` when named. Time entries filter on `sfy24__Start__c`; the recipes state the date field per object.
3. **Aggregate in SOQL, not in your head.** One query per measure. Combine two queries client-side only when the measures live on different objects (actual versus estimated, logged versus capacity); join them on the group name.
4. **Group with relationship fields** (`GROUP BY sfy24__Operation__r.sfy24__Team__r.Name`) and date functions: `CALENDAR_YEAR(f)`, `CALENDAR_MONTH(f)`, `WEEK_IN_YEAR(f)`, `DAY_ONLY(f)`. For DateTime fields wrap in `convertTimezone`: `DAY_ONLY(convertTimezone(sfy24__Start__c))`. Every non-aggregate field in SELECT must appear in GROUP BY, and the expression must be written identically in SELECT, GROUP BY and ORDER BY. Aliases are fine in SELECT; ORDER BY uses the expression, not the alias.
5. **Filter groups with `HAVING`**, e.g. `HAVING SUM(sfy24__DurationMinutes__c) > 0`; row filters stay in `WHERE`.
6. **Exclude running time entries** with `sfy24__Stop__c != NULL` before summing durations (the duration formulas are meaningless while Stop is empty).
7. **Convert units after the query:** minutes / 60 = hours; operation durations follow `sfy24__Duration_Type__c` (Hours or Minutes): group by it and convert.
8. **Respect limits.** An aggregate query returns at most 2,000 groups: split by period when grouping by employee, day and PO together. Date-function groups are weeks starting 1 January (`WEEK_IN_YEAR` is not ISO-8601): label weeks "week n" and say so when the year boundary is crossed. Semi-joins: at most two per query, never on the same object as the outer query, never nested.
9. **Ratios need two queries.** Compute `a / b` yourself, guard division by zero, show numerator and denominator next to the percentage.
10. **No scores or rankings of people.** Ratios and KPIs (utilisation, productivity, output per hour) are for a team, the plant, an order or a machine, or for the signed-in user themselves; never per named colleague. Raw hours per person are fine, sorted by name and without a chart that compares people. Asked to rank or score colleagues: say the plugin does not do that and offer the team figure ([people.md](../../shared/people.md)).

## Output conventions

Answer as in [replies.md](../../shared/replies.md). Chart only when the client can render one: bar chart for categories, line for trends over time, stacked bar for mixes (activity mix, status mix); always keep the table. If charts are unsupported, do not mention them. State assumptions that change the result: team definition (work team via operation, home team via `EmployeeTeam__c`), working days used for capacity, approximations when a completion date is derived from last time entry. Do not export or schedule reports.

## Known approximations (say them when used)

| KPI | Approximation |
|---|---|
| Operation or PO finish date | no stored completion date: last `sfy24__Stop__c` of its time entries |
| On-time delivery | finish date above compared with `sfy24__Delivery_Date__c` of the PO |
| Lead time | `sfy24__Released_Date__c` to last stop |
| Utilisation | logged minutes divided by expected minutes ([expected-hours.md](../../shared/expected-hours.md)); includes overlapping parallel entries |
| Scrap period | `CreatedDate` of `sfy24__OperationScrap__c` (no business date) |
| OEE average | simple average of OEE records unless weighted by `AvailableTime__c` |

## Picking a recipe

| Question | Recipe |
|---|---|
| hours per employee per week (raw hours, by name), per team per month | 1, 2 |
| actual versus estimated hours per order | 3 |
| utilisation of a team, or my utilisation | 4 |
| throughput, output quantity, productivity of a team or my productivity | 5, 6, 14 |
| lead time, on-time delivery | 7, 8 |
| scrap by reason, scrap rate | 9, 10 |
| OEE per machine | 11 |
| activity mix, backlog hours | 12, 13 |
| incidents per month or per machine | `incidents-equipment` |
