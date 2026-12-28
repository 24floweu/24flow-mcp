---
name: team-status
description: 'Gives the status of a 24Factory team or the whole shop floor across all topics at once - late orders, work in process and buffer, hours registered and who is clocked in, absences, capacity load, open incidents and machines with a problem - as a short status overview or as a shift handover report. Use when a question does not name one topic, e.g. "how is team Assembly doing", "status of Welding", "anything I should worry about today", "are we on track this week", "what''s going on on the shop floor", and for handovers: "make a handover for Welding", "my shift is ending, what do I hand over", "summary of the early shift". For a question about one topic use that topic''s skill.'
---

# Team status

The state of one team (or the whole plant) across all topics, built from the other skills' recipes. Two formats: a **status overview** ("how are we doing") and a **shift handover** ("what do I hand over"). It reports what is going on and what is open; it changes nothing.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md).

## 1. Format

| The user asks | Format |
|---|---|
| how is X doing, status, on track, anything to worry about, overview | **Status overview** (sections 3 and 4) |
| handover, my shift is ending, summary of the shift | **Shift handover** (section 5) |

When unsure, use the status overview: it is shorter and cheaper.

## 2. Scope

- **Team.** The team named. "We", "my team", "my shift" = the current user's team ([identity.md](../../shared/identity.md)); say which team you took. No team named and none found: give the plant-wide status overview, or ask once for a handover. Never invent a team.
- **Period.** Status overview: today for hours, absences and incidents; "this week" when the user says so; the next 14 days for capacity. Handover: default today 08:00–17:00 in the user's time zone, also when asked after 17:00 (the shift that just ended); "late shift" = today from 17:00; use times the user gives. Write boundaries in UTC for the queries ([soql-conventions.md](../../shared/soql-conventions.md)). State the period in the answer.
- **Next team** (handover only). If the user names one, use it in the title; otherwise "to the next shift".

## 3. Status overview: collect with counts

First read the user's time zone ([identity-queries.md](../../shared/identity-queries.md), "Time zone") to set today's boundaries. Then run these queries **together, in one step**. `{teamId}` from [identity.md](../../shared/identity.md); `{dayStart}`/`{dayEnd}` are today's boundaries in the user's time zone, written in UTC ([soql-conventions.md](../../shared/soql-conventions.md)). Without a team, drop the team filters (plant-wide). Remove the `-- fields` line before running.

```sql
-- fields: sfy24__ProductionOrder__c, sfy24__Operation__c
-- 1 late orders with open work of the team, per status, with the oldest delivery date
SELECT sfy24__ProductionOrder_Status__c, COUNT(Id) n, MIN(sfy24__Delivery_Date__c) oldest
FROM sfy24__ProductionOrder__c
WHERE sfy24__ProductionOrder_Status__c != 'Done' AND sfy24__Delivery_Date__c < TODAY
  AND Id IN (SELECT sfy24__Production_Order__c FROM sfy24__Operation__c WHERE sfy24__Team__c = '{teamId}' AND sfy24__Is_Finished__c = FALSE)
GROUP BY sfy24__ProductionOrder_Status__c
```
```sql
-- fields: sfy24__Operation_Routing__c
-- 2 work in process and waiting in the buffer
SELECT sfy24__Status__c, COUNT(Id) n FROM sfy24__Operation_Routing__c
WHERE sfy24__From__c = '{teamId}' AND sfy24__Status__c IN ('INBUFFER','INPROCESS') GROUP BY sfy24__Status__c
```
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
-- 3a clocked in now (entries without a stop)
SELECT COUNT() FROM sfy24__Time_Entry__c
WHERE sfy24__Stop__c = NULL AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
```
```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
-- 3b minutes registered today (closed entries only)
SELECT SUM(sfy24__DurationMinutes__c) minutes FROM sfy24__Time_Entry__c
WHERE sfy24__Stop__c != NULL AND sfy24__Start__c >= {dayStart} AND sfy24__Start__c < {dayEnd}
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
```
```sql
-- fields: sfy24__EmployeePlanning__c, sfy24__EmployeeTeam__c
-- 4 absent today (names needed, so rows)
SELECT sfy24__Employee__r.Name, sfy24__PlannedStart__c, sfy24__PlannedEnd__c FROM sfy24__EmployeePlanning__c
WHERE sfy24__Type__c IN ('VACATION','SICKNESS','OTHER') AND sfy24__PlannedStart__c < {dayEnd} AND sfy24__PlannedEnd__c > {dayStart}
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
```
```sql
-- fields: sfy24__SchedMtoTeamCapacity__c
-- 5 capacity: days above 80 % in the next 14 days (skip when Schedule4MTO is not installed); capacities are minutes: show them as hours
SELECT sfy24__Date__c, sfy24__Capacity__c, sfy24__Required_Capacity__c, sfy24__Available_Capacity__c FROM sfy24__SchedMtoTeamCapacity__c
WHERE sfy24__Team__c = '{teamId}' AND sfy24__Date__c = NEXT_N_DAYS:14 AND (sfy24__Capacity__c > 80 OR (sfy24__Available_Capacity__c = 0 AND sfy24__Required_Capacity__c > 0))
ORDER BY sfy24__Date__c
```
```sql
-- fields: sfy24__Incident__c, sfy24__TeamEquipment__c
-- 6 open incidents of the team per machine and status (part 1: equipment of the team; part 2: same with FromTeam__c = '{teamId}' OR ToTeam__c = '{teamId}' instead of the semi-join; merge)
SELECT sfy24__Equipment__r.Name machine, sfy24__Status__c, COUNT(Id) n FROM sfy24__Incident__c
WHERE sfy24__Status__c != 'Finished'
  AND sfy24__Equipment__c IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')
GROUP BY sfy24__Equipment__r.Name, sfy24__Status__c
```
```sql
-- fields: sfy24__Equipment__c, sfy24__TeamEquipment__c
-- 7 machines of the team that are not green
SELECT Name, sfy24__ANDON_Status__c FROM sfy24__Equipment__c
WHERE sfy24__ANDON_Status__c IN ('Red','Orange','Blue') AND Id IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')
```

Also run query 1 with `sfy24__Delivery_Date__c = NULL` instead of `< TODAY` (without the `MIN`). When it returns rows, add "<n> without a delivery date, lateness unknown" to the orders line, also in a handover.

For the escalated incidents in "Needs attention", list them with one more query (`Name`, `sfy24__Subject__c`, `sfy24__Equipment__r.Name`, `sfy24__Status__c = 'Escalated'`). Do not run the full recipes of the other skills for a status overview.

**Every number in the answer comes from these query results**, added up from the grouped rows where needed (incidents per machine: add the statuses of that machine). Open is not total ([replies.md](../../shared/replies.md)). Do not reuse a number from another part of the answer or from memory.

## 4. Status overview: answer

One headline sentence with the verdict and the one or two things that need attention most ("FINAL ASSEMBLY is behind: 6 orders past delivery, 3 escalated safety incidents"). Then the assumption line (period, team, time zone) and:

| Area | Now |
|---|---|
| Orders | <n> late (oldest delivery <date>) · <n> in process · <n> waiting in buffer |
| People | <n> clocked in · <n> absent (<names>) |
| Hours | <total> h registered today |
| Capacity | days above 80 % (<date> <n> %), or "below 80 % all days" |
| Incidents | <n> open (<n> escalated) |
| Machines | <machines not green, or "all running"> |

Then a short "Needs attention" list (at most five lines: escalated incident, red machine, late order in process, entry still running, day over capacity) and stop. Offer the details or a full handover in one line; do not list every order or incident.

## 5. Shift handover

Collect with the recipes of the other skills, one query per section; run independent queries together:

| Section | Recipe |
|---|---|
| Team members | `teams-skills` recipe 1 |
| Absent in the shift | `capacity` recipe 2 for the shift day |
| Hours registered in the shift | `timesheets` recipe 3 (entries of the team), with `sfy24__Start__c` within the shift; closed entries only for hours |
| Still clocked in | `timesheets` recipe 9 |
| Work in process and waiting | `production-orders` recipes 6 and 5 |
| Late orders of the team | `production-orders` recipe 2, filtered on orders with open operations of the team |
| Open incidents | `incidents-equipment` recipe 2 (team: both parts), plus incidents created during the shift |
| Machines with a problem | `incidents-equipment` recipe 1 for the team's machines |

Team membership is the home team ([identity.md](../../shared/identity.md)); work in process and buffer use the routing's From team. Take counts from aggregate queries or the full result.

```
Shift handover: <from team> → <next team or "next shift">
<date>, <HH:mm>–<HH:mm> (<time zone>)

To pick up first
- <one line per urgent item: escalated incident, red machine, late order in process, entry still running>

People      <n> worked, <n> absent (<names>), <n> still clocked in (<names>)
Hours       <total> h registered (<per person, in name order, in the table below>)
In process  <n> orders · Waiting in buffer <n> orders
Late        <n> orders past delivery date
Incidents   <n> open (<n> escalated), <n> new this shift
Machines    <list of machines not green, or "all running">
```

Then one table per section that has rows, in the order of the table above. List every order and incident the queries return; do not shorten the lists. Sections without rows get one line ("No open incidents on Welding's machines or raised by Welding"), with the reason when [empty-is-not-zero.md](../../shared/empty-is-not-zero.md) applies.

Keep it factual: no causes, no advice beyond "to pick up first". If the user wants to send it, give the text ready to paste; sending is up to them.
