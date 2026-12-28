# Report recipes

Conventions: `{period}` is a SOQL date literal (`THIS_WEEK`, `LAST_MONTH`, `LAST_N_MONTHS:3`, `THIS_QUARTER`, `THIS_YEAR`), `{teamId}` / `{employeeId}` come from [identity.md](../../../shared/identity.md). All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. Minutes are converted to hours (/ 60) in the presentation. Every sum of time entries excludes running entries with `sfy24__Stop__c != NULL`.

Index: 1 hours per employee per week · 2 hours per team per month · 3 hours per production order versus estimated · 4 utilisation of a team (or my own) versus capacity · 5 throughput: operations finished per team per week · 6 output quantity per team per week · 7 production order lead time · 8 on-time delivery rate · 9 scrap by reason and by operation · 10 scrap rate from output traces · 11 oEE per equipment · 12 activity mix per month · 13 open backlog hours per team · 14 productivity of a team or my own (quantity per hour). No recipe scores or ranks named employees ([people.md](../../../shared/people.md)).

### 1. Hours per employee per week

**Ask like:** "hours per employee per week last month" · "weekly hours of my team" · "my hours per week this quarter"
**Inputs:** `{period}` (default `LAST_N_WEEKS:4`); optional `{teamId}` (home team)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Employee__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name emp, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)) yr,
       WEEK_IN_YEAR(convertTimezone(sfy24__Start__c)) wk, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
GROUP BY sfy24__Employee__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Start__c))
ORDER BY sfy24__Employee__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Start__c))
```
**Present as:** pivot rows employees in name order, columns weeks ("wk 47"), cells hours, row and column totals. Raw hours only: no ranking, no utilisation per person, no remarks on who worked more or less ([people.md](../../../shared/people.md)). Chart: team total per week only, never one bar or line per person.
**Notes:** drop the team clause for everyone (watch the 2,000-group limit: split the period). `WEEK_IN_YEAR` counts from 1 January, not ISO weeks. `LAST_N_WEEKS:4` is a valid literal.

### 2. Hours per team per month

**Ask like:** "hours per team per month" · "how many hours did each team book this year" · "monthly hours Welding vs Assembly"
**Inputs:** `{period}` (default `LAST_N_MONTHS:6`)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__r.sfy24__Team__r.Name team, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)) yr,
       CALENDAR_MONTH(convertTimezone(sfy24__Start__c)) mo, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL AND sfy24__Operation__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), CALENDAR_MONTH(convertTimezone(sfy24__Start__c))
ORDER BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), CALENDAR_MONTH(convertTimezone(sfy24__Start__c))
```
**Present as:** pivot teams by month (labels "Nov 2026"), totals; line or grouped bar chart per team.
**Notes:** work-team definition (team of the operation). Entries without operation are excluded; give their total separately with `timesheets` recipe 13 if material. For home-team hours run recipe 1 per team.

### 3. Hours per production order versus estimated

**Ask like:** "actual versus estimated hours per order" · "which orders overran their estimate" · "is PO-0042 within budget"
**Inputs:** `{period}` applied to the PO delivery date (default `THIS_MONTH`); optional `{poName}`
**SOQL (actual):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name po, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Delivery_Date__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Production_Order__r.Name
ORDER BY sfy24__Operation__r.sfy24__Production_Order__r.Name
```
**SOQL (estimated):**
```sql
-- fields: sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Production_Order__r.Name po, sfy24__Duration_Type__c unit, SUM(sfy24__Estimated_Duration__c) est
FROM sfy24__Operation__c
WHERE sfy24__Production_Order__r.sfy24__Delivery_Date__c = {period}
GROUP BY sfy24__Production_Order__r.Name, sfy24__Duration_Type__c
ORDER BY sfy24__Production_Order__r.Name
```
**Present as:** columns PO, Estimated h, Actual h, Variance h, Variance %; sort by variance descending; flag over +10 %. Total row. Chart: grouped bar estimated vs actual.
**Notes:** add `AND sfy24__Production_Order__r.Name = '{poName}'` (estimated) and the same on the actual path for one order. Convert `unit` Minutes to hours before adding. For orders still in progress the comparison is partial: label them. Operations without estimate (null) count as 0 estimated. `sfy24__Duration__c` on the operation is a stored effective duration that may be filled by an integration: do not use it instead of the time entries.

### 4. Utilisation of a team (or my own) versus capacity

**Ask like:** "utilisation of team Assembly this month" · "my utilisation last week" · "are we using our capacity"
**Inputs:** `{teamId}` (or `{employeeId}` of the signed-in user for "my utilisation"), `{period}` (default `LAST_MONTH`)
**SOQL (logged minutes per member):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Employee__r.Name
ORDER BY sfy24__Employee__r.Name
```
**SOQL (daily capacity per member):**
```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Employee__c
SELECT sfy24__Employee__r.Name emp, sfy24__CapacityRenewableDaily__c teamCap, sfy24__Employee__r.sfy24__CapacityRenewableDaily__c empCap
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Employee__r.Name
```
**SOQL (days to subtract: company days):**
```sql
-- fields: sfy24__Company_Time_Off__c
SELECT sfy24__Date__c FROM sfy24__Company_Time_Off__c WHERE sfy24__Date__c = {period} ORDER BY sfy24__Date__c
```
**Present as:** the team total only: Capacity h (daily capacity x working days, summed over the members), Logged h, Utilisation %, plus a row per week for a trend. The per-member queries only feed the team total: never show utilisation per named colleague ([people.md](../../../shared/people.md)). For "my utilisation" show the user's own row only. Chart: bar per week with a 100 % line.
**Notes:** capacity per employee and day follows [expected-hours.md](../../../shared/expected-hours.md): Employee Planning, then the work schedule, then `CapacityRenewableDaily__c` (`EmployeeTeam__c`, else `Employee__c`). `CapacityRenewableDaily__c` is often empty, so run the planning and work schedule queries from that file before falling back to the capacity query above. Subtract absences (`capacity` recipe 2) and company days. State which sources were used. Members without any source are left out of the total: say how many, without naming them as a problem. Parallel entries can push utilisation above 100 %.

### 5. Throughput: operations finished per team per week

**Ask like:** "throughput per team per week" · "how many operations did we finish last month" · "operations completed per week in Welding"
**Inputs:** `{period}` (default `LAST_N_WEEKS:8`)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__r.sfy24__Team__r.Name team, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)) yr,
       WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c)) wk, COUNT_DISTINCT(sfy24__Operation__c) ops
FROM sfy24__Time_Entry__c
WHERE sfy24__Confirm__c = TRUE AND sfy24__Stop__c = {period} AND sfy24__Operation__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c))
ORDER BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c))
```
**Present as:** pivot team by week, count of operations, total and weekly average; line chart per team.
**Notes:** the operation has no completion timestamp, so "finished" = a time entry stopped with the Completed flag (`Confirm__c`). Operations finished by other means (status set manually or by an integration) are missed; say so. Distinct count per week, so an operation confirmed twice counts once.

### 6. Output quantity per team per week

**Ask like:** "how many pieces did each team produce per week" · "output per team last month" · "produced quantity per week"
**Inputs:** `{period}` (default `LAST_N_WEEKS:8`)
**SOQL:**
```sql
-- fields: sfy24__Operation_Output_Trace__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__r.sfy24__Team__r.Name team, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)) yr,
       WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c)) wk, SUM(sfy24__Quantity_Completed__c) qty
FROM sfy24__Operation_Output_Trace__c
WHERE sfy24__Type__c = 'Output' AND sfy24__Stop__c = {period}
GROUP BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c))
ORDER BY sfy24__Operation__r.sfy24__Team__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Stop__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Stop__c))
```
**Present as:** pivot team by week, quantity, totals; bar chart per week.
**Notes:** output traces are written when a time entry is stopped with a quantity greater than 0. Quantities of different products are summed as pieces: mention it. Cross-check with time entries (`timesheets` recipe 14) if traces seem missing.

### 7. Production order lead time

**Ask like:** "average lead time of production orders" · "how long did PO-0042 take from release" · "lead time per product last quarter"
**Inputs:** `{period}` on the release date (default `LAST_N_MONTHS:3`)
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c, sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name po, sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Released_Date__c rel,
       MIN(sfy24__Start__c) firstStart, MAX(sfy24__Stop__c) lastStop
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__r.sfy24__Production_Order__r.sfy24__ProductionOrder_Status__c = 'Done'
  AND sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Released_Date__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Production_Order__r.Name, sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Released_Date__c
ORDER BY sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Released_Date__c
LIMIT 500
```
**Present as:** columns PO, Released, First work, Finished (last stop), Lead time days (finished minus released), Wait days (first work minus released). Headline: average and median lead time, count of orders.
**Notes:** finish date is the last stop of any time entry of the order (no completion date is stored). Orders finished without time entries are missing. Per product: add `sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Product__r.Name` to SELECT and GROUP BY and average client-side. Lead time here is elapsed calendar time, not working days.

### 8. On-time delivery rate

**Ask like:** "on-time delivery rate this quarter" · "how many orders were delivered late" · "OTD last month"
**Inputs:** `{period}` on the delivery date (default `LAST_QUARTER`)
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c, sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name po, sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Delivery_Date__c due,
       MAX(sfy24__Stop__c) lastStop
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__r.sfy24__Production_Order__r.sfy24__ProductionOrder_Status__c = 'Done'
  AND sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Delivery_Date__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Production_Order__r.Name, sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Delivery_Date__c
ORDER BY sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Delivery_Date__c
LIMIT 500
```
**SOQL (orders still open and already late, to complete the picture):**
```sql
-- fields: sfy24__ProductionOrder__c
SELECT COUNT(Id) lateOpen
FROM sfy24__ProductionOrder__c
WHERE sfy24__Delivery_Date__c = {period} AND sfy24__Delivery_Date__c < TODAY AND sfy24__ProductionOrder_Status__c != 'Done'
```
**Present as:** headline "On time: 41 of 48 (85 %), plus 3 still open and late". On time = date of `lastStop` on or before `due`. Table of late orders: PO, due, finished, days late.
**Notes:** approximation: last production time registered stands in for delivery (shipping is not in the model). Say so. Rate = on time / (finished + still open and late). Orders without a delivery date are in no period: count them (`sfy24__Delivery_Date__c = NULL`) and say how many are not in the rate.

### 9. Scrap by reason and by operation

**Ask like:** "scrap by reason" · "which operations scrap the most" · "scrap last month per team"
**Inputs:** `{period}` on creation date (default `LAST_N_MONTHS:3`)
**SOQL (by reason):**
```sql
-- fields: sfy24__OperationScrap__c
SELECT sfy24__Reason__c reason, SUM(sfy24__Quantity__c) qty, COUNT(Id) records
FROM sfy24__OperationScrap__c
WHERE CreatedDate = {period}
GROUP BY sfy24__Reason__c
ORDER BY SUM(sfy24__Quantity__c) DESC
```
**SOQL (by operation and team):**
```sql
-- fields: sfy24__OperationScrap__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__r.sfy24__Team__r.Name team, sfy24__Production_Order__r.Name po, sfy24__Operation__r.sfy24__Subject__c op,
       SUM(sfy24__Quantity__c) qty
FROM sfy24__OperationScrap__c
WHERE CreatedDate = {period}
GROUP BY sfy24__Operation__r.sfy24__Team__r.Name, sfy24__Production_Order__r.Name, sfy24__Operation__r.sfy24__Subject__c
ORDER BY SUM(sfy24__Quantity__c) DESC
LIMIT 20
```
**Present as:** Pareto table (reason, qty, share %, cumulative %) and a top-20 table by operation. Chart: Pareto bar. Reasons are a fixed list (`Operator error`, `Improper setup`, `Poor tool quality`, ...).
**Notes:** the object has no business date, so `CreatedDate` is the period. An empty reason shows as "(no reason)". Scrap booked through time entries also appears as output traces of type `Scrap` (recipe 10): the two sources are separate; do not add them.

### 10. Scrap rate from output traces

**Ask like:** "scrap rate per team" · "what percentage of output was scrapped" · "rework quantity this month"
**Inputs:** `{period}` (default `THIS_MONTH`)
**SOQL:**
```sql
-- fields: sfy24__Operation_Output_Trace__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__r.sfy24__Team__r.Name team, sfy24__Type__c kind, SUM(sfy24__Quantity_Completed__c) qty
FROM sfy24__Operation_Output_Trace__c
WHERE sfy24__Stop__c = {period}
GROUP BY sfy24__Operation__r.sfy24__Team__r.Name, sfy24__Type__c
ORDER BY sfy24__Operation__r.sfy24__Team__r.Name
```
**Present as:** columns Team, Output, Scrap, Rework, Scrap % = scrap / (output + scrap), Rework %. Total row. Chart: stacked bar.
**Notes:** types are `Output`, `Scrap`, `Rework`. Teams with no output and no scrap are absent. Divide-by-zero shows "n/a".

### 11. OEE per equipment

**Ask like:** "OEE per machine" · "which machine has the lowest OEE" · "availability and performance of the press this month"
**Inputs:** `{period}` on OEE start date (default `LAST_N_MONTHS:3`)
**SOQL:**
```sql
-- fields: sfy24__OEE__c, sfy24__Equipment_Assignment__c, sfy24__Equipment__c
SELECT sfy24__EquipmentAssignment__r.sfy24__Equipment__r.Name eq, AVG(sfy24__OEE__c) oee, AVG(sfy24__Availability__c) avail,
       AVG(sfy24__Performance__c) perf, AVG(sfy24__Quality__c) qual, SUM(sfy24__AvailableTime__c) availMin,
       SUM(sfy24__UnplannedStops__c) unplannedMin, SUM(sfy24__GoodPartsCount__c) good, SUM(sfy24__TotalUnitsProduced__c) total
FROM sfy24__OEE__c
WHERE sfy24__StartDate__c = {period}
GROUP BY sfy24__EquipmentAssignment__r.sfy24__Equipment__r.Name
ORDER BY AVG(sfy24__OEE__c)
LIMIT 200
```
**Present as:** columns Equipment, OEE %, Availability %, Performance %, Quality %, Unplanned stops (h), Good / total parts; lowest OEE first. Chart: bar of OEE with the three factors as small multiples.
**Notes:** OEE = availability x performance x quality (formula on each record). `AVG` is unweighted across records: for a weighted quality use `good / total`, for weighted availability use `(availMin - unplannedMin) / availMin`, and say which one is shown. Percent formulas can come back as fractions (0.85) or percent values: check the first row before formatting.

### 12. Activity mix per month

**Ask like:** "activity mix this year" · "how much time goes to setup versus production" · "share of downtime per month"
**Inputs:** `{period}` (default `LAST_N_MONTHS:6`); optional `{teamId}` (home team)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Time_Activity__c, sfy24__EmployeeTeam__c
SELECT sfy24__Time_Activity__r.Name activity, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)) yr,
       CALENDAR_MONTH(convertTimezone(sfy24__Start__c)) mo, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
GROUP BY sfy24__Time_Activity__r.Name, CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), CALENDAR_MONTH(convertTimezone(sfy24__Start__c))
ORDER BY CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), CALENDAR_MONTH(convertTimezone(sfy24__Start__c)), SUM(sfy24__DurationMinutes__c) DESC
```
**Present as:** matrix activity by month with hours and share % of the month; chart: 100 % stacked bar per month.
**Notes:** drop the team clause for the whole plant. Activities are customer-defined: do not label any as productive or unproductive unless the user says so.

### 13. Open backlog hours per team

**Ask like:** "how many hours of work are open per team" · "backlog per team" · "workload ahead for Assembly"
**Inputs:** none
**SOQL:**
```sql
-- fields: sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Team__r.Name team, sfy24__Duration_Type__c unit, COUNT(Id) ops, SUM(sfy24__Estimated_Duration__c) est
FROM sfy24__Operation__c
WHERE sfy24__Is_Finished__c = FALSE AND sfy24__Status__c NOT IN ('Completed', 'Closed', 'Canceled')
GROUP BY sfy24__Team__r.Name, sfy24__Duration_Type__c
ORDER BY sfy24__Team__r.Name
```
**Present as:** columns Team, Open operations, Estimated hours (Minutes divided by 60 plus Hours), Daily capacity (`sfy24__Team__c.sfy24__CapacityRenewableDaily__c` in hours), Days of work = hours / daily capacity. Chart: bar of estimated hours.
**Notes:** estimates are totals, not remaining work; mention that partly done operations are counted fully. Operations without team appear as "(no team)".

### 14. Productivity of a team or my own (quantity per hour)

**Ask like:** "output per hour of team Assembly" · "pieces per hour per week in Welding" · "my productivity this month"
**Inputs:** `{period}` (default `LAST_MONTH`); `{teamId}`, or `{employeeId}` of the signed-in user only
**SOQL (team, per week):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT CALENDAR_YEAR(convertTimezone(sfy24__Start__c)) yr, WEEK_IN_YEAR(convertTimezone(sfy24__Start__c)) wk,
       SUM(sfy24__Quantity_Completed__c) qty, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL AND sfy24__Quantity_Completed__c > 0
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
GROUP BY CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Start__c))
HAVING SUM(sfy24__DurationMinutes__c) > 0
ORDER BY CALENDAR_YEAR(convertTimezone(sfy24__Start__c)), WEEK_IN_YEAR(convertTimezone(sfy24__Start__c))
```
**SOQL (my own):** the same query with `AND sfy24__Employee__c = '{employeeId}'` in place of the team semi-join, where `{employeeId}` is the employee linked to the signed-in user ([identity.md](../../../shared/identity.md)).
**Present as:** columns Week, Quantity, Hours (on entries with quantity), Qty per hour; Total row. Chart: line of qty per hour per week.
**Notes:** only entries that carry a quantity are counted, in both numerator and denominator, so setup and indirect work do not lower the figure. Different operations and products are not comparable: use it as a trend and say so. There is no version per named colleague: asked for "who produces the most" or productivity of another person, say the plugin does not score or rank colleagues and offer the team figure ([people.md](../../../shared/people.md)).
