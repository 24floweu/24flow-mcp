# Time registration recipes

Conventions: `{period}` is a SOQL date literal (default `THIS_WEEK`, see SKILL.md), `{employeeId}` / `{teamId}` come from `24flow-identity`. All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. Durations are minutes; divide by 60 for hours when presenting. Every aggregate adds `sfy24__Stop__c != NULL` because running entries have a meaningless negative duration.

Index: 1 entries of employee (me or user X) · 2 hours of employee per PO · 3 entries of team · 4 hours per day of employee · 5 week grid of a team · 6 hours per PO · 7 hours per operation of a PO · 8 hours per activity · 9 clocked in now per team · 10 my running entries · 11 forgotten running entries · 12 missing registrations today · 13 entries without operation · 14 quantity completed per operation · 15 time off · 16 who worked on a PO · 17 operations I completed.

### 1. Entries of an employee (me or user X)

**Ask like:** "show my time registrations this week" · "what did Jan Peeters register yesterday" · "my entries last month"
**Inputs:** `{employeeId}`, `{period}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Time_Activity__c, sfy24__Operation__c
SELECT sfy24__Start__c, sfy24__Stop__c, sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name,
       sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Production_Order__r.Name,
       sfy24__DurationMinutes__c, sfy24__Quantity_Completed__c, sfy24__Confirm__c, sfy24__Comment__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Start__c = {period}
ORDER BY sfy24__Start__c DESC
LIMIT 200
```
**Present as:** columns Date, Start-Stop (local time), Activity, Production order, Operation, Hours, Qty, Comment. Total row with sum of hours of finished entries. Rows with `Stop__c` null show "running since hh:mm" and are excluded from the total.
**Notes:** for the user's own entries resolve "me" through `24flow-identity`. Compute the total from recipe 4 or 2 when the list is cut at 200.

### 2. Hours of an employee per production order

**Ask like:** "hours of Jan Peeters last month per production order" · "my hours per PO this week" · "how long did I work on each order"
**Inputs:** `{employeeId}`, `{period}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name po, SUM(sfy24__DurationMinutes__c) mins, COUNT(Id) entries
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Production_Order__r.Name
ORDER BY SUM(sfy24__DurationMinutes__c) DESC
```
**Present as:** columns Production order, Hours, Entries; Total row. A null `po` group is shown as "(no production order)".
**Notes:** the path via the operation is reliable; entries that carry only `sfy24__ProductionOrder__c` and no operation land in the null group. Run the variant below when the null group is large and merge the rows.
```sql
-- fields: sfy24__Time_Entry__c
SELECT sfy24__ProductionOrder__r.Name po, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
  AND sfy24__Operation__c = NULL AND sfy24__ProductionOrder__c != NULL
GROUP BY sfy24__ProductionOrder__r.Name
```

### 3. Entries of a team

**Ask like:** "time registrations of team Assembly this week" · "what was booked on Welding operations yesterday" · "hours of the Packing team"
**Inputs:** `{teamId}`, `{period}`
**SOQL (work team: operations belonging to the team):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Start__c, sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name,
       sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Production_Order__r.Name,
       sfy24__DurationMinutes__c, sfy24__Stop__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__r.sfy24__Team__c = '{teamId}' AND sfy24__Start__c = {period}
ORDER BY sfy24__Start__c DESC
LIMIT 200
```
**SOQL (home team: members of the team, incl. entries without operation):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Start__c, sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name,
       sfy24__Operation__r.sfy24__Subject__c, sfy24__DurationMinutes__c, sfy24__Stop__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__Start__c = {period}
ORDER BY sfy24__Start__c DESC
LIMIT 200
```
**Present as:** columns Date, Employee, Activity, Operation, PO, Hours; subtotal per employee when asked "per person" (use recipe 5). State which team definition was used.
**Notes:** for a Cluster include its Cells: add `OR sfy24__Operation__r.sfy24__Team__r.sfy24__Parent_Team__c = '{teamId}'` to the work-team WHERE (no semi-join, so OR is allowed). Running rows show "running".

### 4. Hours per day of an employee

**Ask like:** "how many hours did I work each day this week" · "daily hours of Jan Peeters last month" · "my overtime this week"
**Inputs:** `{employeeId}`, `{period}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c
SELECT DAY_ONLY(convertTimezone(sfy24__Start__c)) d, SUM(sfy24__DurationMinutes__c) mins, COUNT(Id) entries
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
GROUP BY DAY_ONLY(convertTimezone(sfy24__Start__c))
ORDER BY DAY_ONLY(convertTimezone(sfy24__Start__c))
```
**Present as:** columns Day (weekday + date), Hours, Entries; Total row. Days without rows are shown as 0.00 only when asked for a full week.
**Notes:** `convertTimezone` makes the day boundary follow the user's time zone. For overtime compare with `sfy24__Employee__c.sfy24__CapacityRenewableDaily__c` (minutes per day); there is no contractual hours field, so state that capacity is the reference. Overlapping entries (parallel employee) inflate the day total.

### 5. Week grid of a team (hours per employee per day)

**Ask like:** "hours per person per day for team Assembly" · "team timesheet this week" · "who worked how much last week in Welding"
**Inputs:** `{teamId}`, `{period}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name emp, DAY_ONLY(convertTimezone(sfy24__Start__c)) d, SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Employee__r.Name, DAY_ONLY(convertTimezone(sfy24__Start__c))
ORDER BY sfy24__Employee__r.Name, DAY_ONLY(convertTimezone(sfy24__Start__c))
```
**Present as:** pivot: rows employees, columns days, cell hours, row total and column total.
**Notes:** home-team definition. Up to 2,000 aggregate rows; for a month and a large team split by week.

### 6. Hours per production order

**Ask like:** "hours booked per production order this month" · "which orders consumed most time" · "total hours on PO-0042"
**Inputs:** `{period}`; optional `{teamId}` to restrict to a work team
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name po, SUM(sfy24__DurationMinutes__c) mins,
       COUNT_DISTINCT(sfy24__Employee__c) people
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL AND sfy24__Operation__c != NULL
GROUP BY sfy24__Operation__r.sfy24__Production_Order__r.Name
ORDER BY SUM(sfy24__DurationMinutes__c) DESC
LIMIT 50
```
**Present as:** columns Production order, Hours, People; Total row; top 50 noted if cut.
**Notes:** for one order replace the filter with `AND sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}'` and group by operation (recipe 7). Add `AND sfy24__Operation__r.sfy24__Team__c = '{teamId}'` for a team. Actual versus estimated hours: `factory-report`.

### 7. Hours per operation of a production order

**Ask like:** "hours per operation on PO-0042" · "where did the time go on order 17" · "time registered per step of PO X"
**Inputs:** `{poName}` (exact PO Name; if several match, list them and ask)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Operation__c opId, sfy24__Operation__r.sfy24__Subject__c subject, sfy24__Operation__r.sfy24__Sequence__c seq,
       sfy24__Operation__r.sfy24__Team__r.Name team, SUM(sfy24__DurationMinutes__c) mins, COUNT_DISTINCT(sfy24__Employee__c) people
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}' AND sfy24__Stop__c != NULL
GROUP BY sfy24__Operation__c, sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Sequence__c, sfy24__Operation__r.sfy24__Team__r.Name
ORDER BY sfy24__Operation__r.sfy24__Sequence__c
```
**Present as:** columns Seq, Operation, Team, Hours, People; Total row. Never show `opId`.
**Notes:** lifetime by default for a single order (say so). Operations without time entries do not appear; list them with `factory-production` recipe "PO detail with operations".

### 8. Hours per activity

**Ask like:** "what did we spend time on this week" · "hours per activity for team Assembly" · "how much downtime did I log"
**Inputs:** `{period}`; optional `{employeeId}` or `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Time_Activity__c
SELECT sfy24__Time_Activity__r.Name activity, sfy24__Time_Activity__r.sfy24__Activity_Code__c code,
       SUM(sfy24__DurationMinutes__c) mins, COUNT(Id) entries
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
GROUP BY sfy24__Time_Activity__r.Name, sfy24__Time_Activity__r.sfy24__Activity_Code__c
ORDER BY SUM(sfy24__DurationMinutes__c) DESC
```
**Present as:** columns Activity, Code, Hours, Share %, Entries; Total row.
**Notes:** add `AND sfy24__Employee__c = '{employeeId}'` for a person. For a team use the home-team semi-join from recipe 5 or the work-team filter from recipe 3. Activities are free-form per customer; do not assume which are "productive".

### 9. Clocked in now (running entries) per team

**Ask like:** "who is clocked in on team Assembly" · "who is working right now in Welding" · "what is running on the shop floor"
**Inputs:** `{teamId}`
**SOQL (work team):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Operation__r.sfy24__Production_Order__r.Name, sfy24__Start__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Stop__c = NULL AND sfy24__Operation__r.sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Start__c
LIMIT 200
```
**SOQL (home team):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Operation__r.sfy24__Production_Order__r.Name, sfy24__Start__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Stop__c = NULL
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
ORDER BY sfy24__Start__c
LIMIT 200
```
**Present as:** columns Employee, Activity, Operation, PO, Since (time), Elapsed (now minus Start). Count in the headline ("5 people clocked in"). Entries started before today are flagged "since <date>", see recipe 11.
**Notes:** no period filter: running means no Stop. Use the home-team query for "who is working", the work-team query for "what is being worked on".

### 10. My running entries

**Ask like:** "am I clocked in" · "what is my current time registration" · "do I have an open entry"
**Inputs:** `{employeeId}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c
SELECT sfy24__Start__c, sfy24__Time_Activity__r.Name, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Operation__r.sfy24__Production_Order__r.Name
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Stop__c = NULL
ORDER BY sfy24__Start__c DESC
```
**Present as:** one line per entry "Assembly step 10 on PO-0042, since 07:58 (3 h 12 min)". If none: "No running entry."
**Notes:** more than one row is normal only when `sfy24__CanStartParallelTimeEntries__c` is true on the employee; otherwise flag it as a data issue. This is read-only: tell the user to stop the entry in the time registration screen.

### 11. Forgotten running entries (started before today)

**Ask like:** "who forgot to clock out" · "open time entries from yesterday" · "stale time registrations"
**Inputs:** optional `{teamId}` (home team)
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c
SELECT sfy24__Employee__r.Name, sfy24__Start__c, sfy24__Time_Activity__r.Name,
       sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Production_Order__r.Name
FROM sfy24__Time_Entry__c
WHERE sfy24__Stop__c = NULL AND sfy24__Start__c < TODAY
ORDER BY sfy24__Start__c
LIMIT 200
```
**Present as:** columns Employee, Started, Days open, Activity, Operation. Highlight the oldest.
**Notes:** restrict to a team by adding the `IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')` clause. These entries distort any hour totals only if someone stops them later with a long duration; mention it.

### 12. Missing registrations today (team members without entries)

**Ask like:** "who in team Assembly has not registered time today" · "who hasn't clocked in" · "missing time registrations this morning"
**Inputs:** `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Employee__c, sfy24__EmployeeTeam__c, sfy24__Time_Entry__c
SELECT Name, sfy24__Email__c, sfy24__Manager__r.Name
FROM sfy24__Employee__c
WHERE Id IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND Id NOT IN (SELECT sfy24__Employee__c FROM sfy24__Time_Entry__c WHERE sfy24__Start__c = TODAY)
ORDER BY Name
LIMIT 200
```
**Present as:** list of names with the count ("3 of 12 have no entry today"). Say the check time.
**Notes:** counts running entries started today as registered. Two semi-joins already; to exclude people on leave run recipe 15 for the team and subtract client-side. On weekends or company days (`sfy24__Company_Time_Off__c`) the list is not meaningful. For "this week" replace `TODAY` with `THIS_WEEK`; for yesterday use `YESTERDAY`.

### 13. Entries without operation

**Ask like:** "time registrations without an operation" · "unassigned time this month" · "what did I book on no order"
**Inputs:** `{period}`; optional `{employeeId}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Time_Activity__c
SELECT sfy24__Start__c, sfy24__Employee__r.Name, sfy24__Time_Activity__r.Name, sfy24__ProductionOrder__r.Name,
       sfy24__DurationMinutes__c, sfy24__Comment__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Operation__c = NULL AND sfy24__Start__c = {period} AND sfy24__Stop__c != NULL
ORDER BY sfy24__Start__c DESC
LIMIT 200
```
**Present as:** columns Date, Employee, Activity, PO, Hours, Comment; total hours and a per-activity subtotal.
**Notes:** legitimate for indirect activities (cleaning, meeting). Treat as an anomaly only for activities that normally need an operation. Add `AND sfy24__Employee__c = '{employeeId}'` for a person.

### 14. Quantity completed per operation

**Ask like:** "how many pieces did we finish per operation this week" · "quantity completed on PO-0042" · "my output today"
**Inputs:** `{period}`; optional `{employeeId}`, `{poName}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Operation__c opId, sfy24__Operation__r.sfy24__Subject__c subject,
       sfy24__Operation__r.sfy24__Production_Order__r.Name po, SUM(sfy24__Quantity_Completed__c) qty,
       SUM(sfy24__DurationMinutes__c) mins
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = {period} AND sfy24__Stop__c != NULL AND sfy24__Operation__c != NULL
  AND sfy24__Quantity_Completed__c > 0
GROUP BY sfy24__Operation__c, sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Production_Order__r.Name
ORDER BY SUM(sfy24__Quantity_Completed__c) DESC
LIMIT 100
```
**Present as:** columns PO, Operation, Qty (period), Hours, Qty per hour (qty / hours); Total qty.
**Notes:** this is quantity registered inside the period. The cumulative quantity and required quantity are on the operation (`sfy24__Quantity_Completed__c`, `sfy24__Quantity_Required__c`, `sfy24__Percentage_completion__c`): query them via `factory-production` when asked for progress. Add `AND sfy24__Employee__c = '{employeeId}'` or `AND sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}'` to scope.

### 15. Time off of an employee or team

**Ask like:** "when is Jan Peeters on leave" · "who of my team is absent next week" · "vacation of team Assembly this month"
**Inputs:** `{employeeId}` or `{teamId}`, `{period}` (for the future use `NEXT_WEEK`, `NEXT_MONTH`)
**SOQL (recorded time off, employee):**
```sql
-- fields: sfy24__Time_Off__c
SELECT sfy24__Employee__r.Name, sfy24__Type__c, sfy24__Status__c, sfy24__Date__c, sfy24__Start_Date__c,
       sfy24__End_Date__c, sfy24__Duration_Minutes__c, sfy24__Scheduled_Minutes__c
FROM sfy24__Time_Off__c
WHERE sfy24__Employee__c = '{employeeId}' AND (sfy24__Date__c = {period} OR sfy24__Start_Date__c = {period})
ORDER BY sfy24__Start_Date__c
LIMIT 200
```
**SOQL (recorded time off, team):**
```sql
-- fields: sfy24__Time_Off__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Type__c, sfy24__Status__c, sfy24__Date__c, sfy24__Start_Date__c,
       sfy24__End_Date__c, sfy24__Duration_Minutes__c
FROM sfy24__Time_Off__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND (sfy24__Date__c = {period} OR sfy24__Start_Date__c = {period})
ORDER BY sfy24__Start_Date__c
LIMIT 200
```
**SOQL (planned absences from employee planning, team):**
```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Type__c, sfy24__Date__c, sfy24__DurationMinutes__c, sfy24__Status__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c IN ('VACATION', 'SICKNESS', 'OTHER') AND sfy24__Date__c = {period}
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
ORDER BY sfy24__Date__c, sfy24__Employee__r.Name
LIMIT 200
```
**Present as:** columns Employee, Type, From, To (or Date), Minutes converted to days or hours, Status. Group by employee for a team.
**Notes:** `Type__c` and `Status__c` of `Time_Off__c` are free text: show them as stored and do not filter on a guessed value. Which of `Date__c` or `Start_Date__c`/`End_Date__c` is filled depends on the integration, hence the OR. Company-wide days: `SELECT sfy24__Date__c FROM sfy24__Company_Time_Off__c WHERE sfy24__Date__c = {period}`. Run the planning query as well when the time-off table is empty and say which source answered.

### 16. Who worked on a production order

**Ask like:** "who worked on PO-0042" · "which employees booked time on order 17" · "people on this production order"
**Inputs:** `{poName}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Employee__c, sfy24__Operation__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__DurationMinutes__c) mins, MIN(sfy24__Start__c) firstStart, MAX(sfy24__Start__c) lastStart, COUNT(Id) entries
FROM sfy24__Time_Entry__c
WHERE (sfy24__ProductionOrder__r.Name = '{poName}' OR sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}')
  AND sfy24__Stop__c != NULL
GROUP BY sfy24__Employee__r.Name
ORDER BY SUM(sfy24__DurationMinutes__c) DESC
```
**Present as:** columns Employee, Hours, First day, Last day, Entries; Total row. Add "still clocked in" names from `sfy24__Stop__c = NULL` with the same WHERE.
**Notes:** lifetime of the order, no period. Planned (not actual) assignments are in `sfy24__Operation_Employee__c`, see `factory-production`.

### 17. Operations I completed (confirmed stops)

**Ask like:** "which operations did I finish this week" · "what did Jan confirm yesterday" · "my completed operations"
**Inputs:** `{employeeId}`, `{period}`
**SOQL:**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Stop__c, sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Production_Order__r.Name,
       sfy24__Quantity_Completed__c, sfy24__Percentage_completion__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Confirm__c = TRUE AND sfy24__Start__c = {period}
ORDER BY sfy24__Stop__c DESC
LIMIT 200
```
**Present as:** columns Finished at, PO, Operation, Qty. Count in headline.
**Notes:** `Confirm__c` means the employee flagged the operation as completed at stop; the operation's own `Is_Finished__c` is the authoritative state (see `factory-production`).
