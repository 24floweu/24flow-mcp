# Timesheet check

Checks the time registrations of a team or an employee over a period against what they should have worked, and lists the deviations. Read-only: it reports which days are ready to approve, it never approves or corrects anything.

**Ask like:** "check the timesheets of team Welding last week" · "timesheet errors for Jan Peeters this month" · "who was planned but has no timesheet" · "are there timesheet issues in my team" · "which days can I approve"

Rules: [shared rules](../../../shared/README.md), in particular [identity.md](../../../shared/identity.md), [expected-hours.md](../../../shared/expected-hours.md), [empty-is-not-zero.md](../../../shared/empty-is-not-zero.md) and [read-only.md](../../../shared/read-only.md). Fields: [24factory fields](../../../shared/products/24factory/fields.md).

## 1. Scope

1. **Org.** If more than one Salesforce connector is connected, confirm the org first (`SELECT Name, IsSandbox, TimeZoneSidKey FROM Organization`) and name it in the answer. Never answer silently from another org than the one the user means.
2. **Who.** Resolve the team or employee with [identity.md](../../../shared/identity.md). A team means its members through `sfy24__EmployeeTeam__c`. An employee in several teams: check the person once and name the teams.
3. **Period.** Default `LAST_WEEK` (Monday to Sunday), because a timesheet check looks back. Use date literals so days follow the user's time zone. State the period.

## 2. Data (one query each)

```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Employee__c
-- members and their work schedule
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__Employee__r.sfy24__CanStartParallelTimeEntries__c,
       sfy24__CapacityRenewableDaily__c, sfy24__Employee__r.sfy24__CapacityRenewableDaily__c,
       sfy24__Employee__r.sfy24__WorkscheduleMondayMin__c, sfy24__Employee__r.sfy24__WorkscheduleTuesdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleWednesdayMin__c, sfy24__Employee__r.sfy24__WorkscheduleThursdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleFridayMin__c, sfy24__Employee__r.sfy24__WorkscheduleSaturdayMin__c,
       sfy24__Employee__r.sfy24__WorkscheduleSundayMin__c
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Employee__r.Name
```

```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
-- planned shifts that touch the period
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c, sfy24__DurationMinutes__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c = 'DEFAULT'
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
ORDER BY sfy24__Employee__r.Name, sfy24__PlannedStart__c
LIMIT 2000
```

```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
-- absences that touch the period (dates only, never the type: see absences.md)
SELECT sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c
FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c IN ('VACATION', 'SICKNESS', 'OTHER')
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}
ORDER BY sfy24__Employee__r.Name, sfy24__PlannedStart__c
LIMIT 2000
```

`{periodStart}` and `{periodEnd}` are the period boundaries in the user's time zone, written in UTC (see [soql-conventions.md](../../../shared/soql-conventions.md)). Do not use a date literal here: planning records that start before the period would be missed.

```sql
-- fields: sfy24__Time_Entry__c
-- registrations in the period, closed and running
SELECT Id, sfy24__Employee__c, sfy24__Employee__r.Name, sfy24__Start__c, sfy24__Stop__c, sfy24__DurationMinutes__c,
       sfy24__Time_Activity__r.Name, sfy24__Operation__c, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Operation__r.sfy24__Team__r.Name, sfy24__Operation__r.sfy24__Status__c,
       sfy24__ProductionOrder__c, sfy24__ProductionOrder__r.Name, sfy24__Confirm__c, sfy24__Comment__c
FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
  AND sfy24__Start__c = {period}
ORDER BY sfy24__Employee__r.Name, sfy24__Start__c
LIMIT 2000
```

```sql
-- fields: sfy24__Company_Time_Off__c
SELECT sfy24__Date__c FROM sfy24__Company_Time_Off__c WHERE sfy24__Date__c = {period}
```

For one employee replace the team semi-join by `= '{employeeId}'`. If the entry query returns 2000 rows, split the period.

## 3. Compute per employee per day

Bucket everything per employee per calendar day (user's time zone). With more than a handful of rows, compute with a script rather than by reading the rows.

- **Expected minutes** of the day, as in [expected-hours.md](../../../shared/expected-hours.md) (say which source was used per employee):
  1. Sum of `DurationMinutes__c` of planned shifts (`DEFAULT`) starting that day.
  2. Else the employee's `Workschedule<Weekday>Min__c`.
  3. Else daily capacity (`EmployeeTeam__c`, then `Employee__c` `CapacityRenewableDaily__c`) on Monday to Friday.
  4. Zero on a company day off and on days covered by an absence. Call such a day "absent", never sickness or vacation ([absences.md](../../../shared/absences.md)).
- **Logged minutes:** sum of `DurationMinutes__c` of closed entries (`Stop__c` filled) that start that day. All entries of the day are added up before comparing.
- **Tolerance:** 15 minutes. Mention it; the user can ask for another.

## 4. Checks

| Status | Rule |
|---|---|
| **Missing** | expected > 0 and no entry that day |
| **Incorrect hours** | logged differs from expected by more than the tolerance (show both) |
| **Unplanned** | entries on a day with expected 0 (weekend, absence, company day off) |
| **Open entry** | `Stop__c` empty and `Start__c` before today: forgotten clock-out |
| **Overlap** | two entries of one employee overlap in time, unless `CanStartParallelTimeEntries__c` is true |
| **Odd duration** | an entry of 0 minutes, negative, or longer than 12 h |
| **Team clocking** | people who started on the same operation (or, without operation, the same PO) at the same minute normally stop together: flag a person whose stop differs by more than the tolerance from the others |
| **Absent but booked** | entries on a day covered by an absence: report both, it is either a wrong absence or a wrong entry |
| **Ready** | none of the above: the day can be approved |

Optional, only when asked or clearly relevant: entries without operation and production order (normal for indirect activities such as cleaning), entries on an operation of another team than the employee's (work team versus home team), `Confirm__c` ticked while the operation is not finished.

## 5. Answer

1. Headline: scope, period, number of problems and of days ready. "Team Welding, 8–14 Dec: 5 problems for 3 people, 28 days ready to approve."
2. Problems, one line each, grouped per employee in name order, in this form:
   - `Emma Stone · Tue 9 Dec · no timesheet (8h planned)`
   - `Tom Peeters · Wed 10 Dec · 6.5h instead of 8h`
   - `Jan Peeters · Sat 13 Dec · 4h without planning`
   - `Maria Rodriguez · Thu 11 Dec · still clocked in since 07:58`
3. A table per employee in name order, never sorted by the difference: Employee, Expected h, Logged h, Difference, Problem days, Ready days, Expected from (planning / work schedule / capacity). The check is about the registrations, not the person: no scores, rankings or remarks on who works more or less ([people.md](../../../shared/people.md)).
4. What was not checked: for example "no planning for 2 people, used the work schedule", "absences from `Time_Off__c` not available in this org", "approval status is not stored in 24Flow".
5. If the data looks like demo data (all entries created by one user on one day, comments such as "demo"), say so.

"Problem" means a deviation from the plan found by this check, not an error flagged by Salesforce. `Confirm__c` means "operation completed", not "approved": never call entries approved or unapproved based on it.

Approving or correcting entries is a change: this plugin is read-only. List the ready days so the user can approve them in 24Flow.
