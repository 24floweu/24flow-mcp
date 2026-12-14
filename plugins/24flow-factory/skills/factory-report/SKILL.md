---
name: factory-report
description: Builds aggregated 24Factory reports with aggregate SOQL - hours per employee per week or team per month, actual versus estimated hours per production order, utilisation against daily capacity, throughput per team, PO lead time, on-time delivery rate, scrap per reason or operation, OEE per equipment, activity mix, backlog hours. Use for "report of hours per team per month", "on-time delivery rate this quarter", "utilisation of my team", "scrap by reason", "OEE per machine", "throughput per week", "how are we doing".
---

# 24Factory reporting

Turns questions about totals, trends, ratios and KPIs into aggregate SOQL (`SUM`, `COUNT`, `AVG`, `GROUP BY`), then presents tables with a short insight. Conventions are in `24flow-context`; fields, statuses and gotchas in `factory-context`; row-level lists are in `factory-time` and `factory-production`. Resolve names with `24flow-identity` to `{employeeId}` / `{teamId}`.

Recipes: [references/report-recipes.md](references/report-recipes.md). The first line `-- fields: <objects>` inside each SQL block is a maintainer comment: drop it before running the query.

## How to build a report

1. **Pick the measure and the grain.** Measure examples: minutes (`sfy24__DurationMinutes__c`), quantity (`sfy24__Quantity_Completed__c`), count. Grain: employee, team, PO, operation, activity, day, week, month. State both in the headline.
2. **Choose the period.** Default `THIS_WEEK` for time questions (say so); for KPIs over time ask nothing and use `LAST_N_MONTHS:3` for trends, `THIS_MONTH` or `LAST_MONTH` when named. Time entries filter on `sfy24__Start__c`; the recipes state the date field per object.
3. **Aggregate in SOQL, not in your head.** One query per measure. Combine two queries client-side only when the measures live on different objects (actual versus estimated, logged versus capacity); join them on the group name.
4. **Group with relationship fields** (`GROUP BY sfy24__Operation__r.sfy24__Team__r.Name`) and date functions: `CALENDAR_YEAR(f)`, `CALENDAR_MONTH(f)`, `WEEK_IN_YEAR(f)`, `DAY_ONLY(f)`. For DateTime fields wrap in `convertTimezone`: `DAY_ONLY(convertTimezone(sfy24__Start__c))`. Every non-aggregate field in SELECT must appear in GROUP BY, and the expression must be written identically in SELECT, GROUP BY and ORDER BY. Aliases are fine in SELECT; ORDER BY uses the expression, not the alias.
5. **Filter groups with `HAVING`**, e.g. `HAVING SUM(sfy24__DurationMinutes__c) > 0`; row filters stay in `WHERE`.
6. **Exclude running time entries** with `sfy24__Stop__c != NULL` before summing durations (the duration formulas are meaningless while Stop is empty).
7. **Convert units after the query:** minutes / 60 = hours; operation durations follow `sfy24__Duration_Type__c` (Hours or Minutes): group by it and convert.
8. **Respect limits.** An aggregate query returns at most 2,000 groups: split by period when grouping by employee, day and PO together. Date-function groups are weeks starting 1 January (`WEEK_IN_YEAR` is not ISO-8601): label weeks "week n" and say so when the year boundary is crossed. Semi-joins: at most two per query, never on the same object as the outer query, never nested.
9. **Ratios need two queries.** Compute `a / b` yourself, guard division by zero, show numerator and denominator next to the percentage.

## Output conventions

- Headline sentence with the number that answers the question and the scope: "Team Assembly logged 412.5 h in November (utilisation 87 %)".
- Table: groups as rows, measures as columns with units, a Total row (and Average where meaningful). Sort largest first, or chronologically for trends.
- One insight line (largest contributor, trend direction, outlier). No speculation about causes.
- Chart only when the client can render one: bar chart for categories, line for trends over time, stacked bar for mixes (activity mix, status mix); always keep the table. If charts are unsupported, do not mention them.
- State assumptions that change the result: team definition (work team via operation, home team via `EmployeeTeam__c`), working days used for capacity, approximations when a completion date is derived from last time entry.
- Do not export or schedule reports; this is read-only. Offer a narrower or different cut as the follow-up.

## Known approximations (say them when used)

| KPI | Approximation |
|---|---|
| Operation or PO finish date | no stored completion date: last `sfy24__Stop__c` of its time entries |
| On-time delivery | finish date above compared with `sfy24__Delivery_Date__c` of the PO |
| Lead time | `sfy24__Released_Date__c` to last stop |
| Utilisation | logged minutes divided by `CapacityRenewableDaily__c` times working days; includes overlapping parallel entries |
| Scrap period | `CreatedDate` of `sfy24__OperationScrap__c` (no business date) |
| OEE average | simple average of OEE records unless weighted by `AvailableTime__c` |
