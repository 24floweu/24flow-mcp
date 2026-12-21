# Incidents and equipment recipes

Conventions: `{teamId}` comes from [identity.md](../../../shared/identity.md); `{period}` is a SOQL date literal on `CreatedDate`. All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. The team of an incident: see [24factory fields](../../../shared/products/24factory/fields.md) (Incident).

Index: 1 machines with ANDON problems · 2 open incidents (plant or team) · 3 incidents per month · 4 incidents per machine, team or status, recurring problems.

### 1. Equipment with ANDON problems

**Ask like:** "which machines are down" · "equipment with red ANDON" · "any machine needing maintenance"
**Inputs:** optional `{andonStatus}` (`Red`, `Orange`, `Blue`, `White`, `Green`)
**SOQL:**
```sql
-- fields: sfy24__Equipment__c, sfy24__TeamEquipment__c
SELECT Name, sfy24__ANDON_Status__c, sfy24__Serial_Number__c, sfy24__Product__r.Name
FROM sfy24__Equipment__c
WHERE sfy24__ANDON_Status__c = '{andonStatus}'
ORDER BY sfy24__ANDON_Status__c, Name
LIMIT 200
```
**Present as:** columns Equipment, Status (label: Red = Halted, Orange = Warning/maintenance required, Blue = Quality problem, White = Completed, Green = Running), Serial number. Count per status.
**Notes:** for "all problems" use `sfy24__ANDON_Status__c IN ('Red', 'Orange', 'Blue')`. Team's equipment: add `AND Id IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')`. Open incidents on the machine: recipe 2 (part 2 with the machine).

### 2. Open incidents

**Ask like:** "open incidents" · "incidents on team Welding" · "which incidents are escalated"
**Inputs:** optional `{teamId}`, `{incidentStatus}`
**SOQL (plant):**
```sql
-- fields: sfy24__Incident__c, sfy24__Equipment__c, sfy24__Team__c
SELECT Name, sfy24__Subject__c, sfy24__Status__c, sfy24__Equipment__r.Name, sfy24__FromTeam__r.Name, sfy24__ToTeam__r.Name,
       sfy24__ProductionOrder__r.Name, sfy24__Operation__r.sfy24__Subject__c, CreatedDate
FROM sfy24__Incident__c
WHERE sfy24__Status__c != 'Finished'
ORDER BY CreatedDate DESC
LIMIT 200
```
**SOQL (team, part 1: raised by or assigned to the team):** add `AND (sfy24__FromTeam__c = '{teamId}' OR sfy24__ToTeam__c = '{teamId}')` to the plant query.
**SOQL (team, part 2: on the team's machines):**
```sql
-- fields: sfy24__Incident__c, sfy24__TeamEquipment__c
SELECT Name, sfy24__Subject__c, sfy24__Status__c, sfy24__Equipment__r.Name, sfy24__ProductionOrder__r.Name, CreatedDate
FROM sfy24__Incident__c
WHERE sfy24__Status__c != 'Finished'
  AND sfy24__Equipment__c IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')
ORDER BY CreatedDate DESC
LIMIT 200
```
**Present as:** columns Incident, Subject, Status, Machine, From team → To team, PO / operation, Opened (days ago). Counts per status (`New`, `Ongoing`, `Escalated`) in the headline.
**Notes:** for a team, run both parts and merge by `Name`; a semi-join cannot sit inside `OR`. Older versions have no `FromTeam__c`/`ToTeam__c` (`INVALID_FIELD`): drop part 1 and add part 3 with `AND sfy24__Operation__r.sfy24__Team__c = '{teamId}'`. Most incidents are raised on a machine; a filter on the operation's team alone usually finds nothing (see [empty-is-not-zero.md](../../../shared/empty-is-not-zero.md)). For a status use `sfy24__Status__c = '{incidentStatus}'`. Remarks is long text; show only on request.

### 3. Incidents per month

**Ask like:** "incidents per month" · "how many incidents on the press this year" · "are incidents going up"
**Inputs:** `{period}` (default `LAST_N_MONTHS:6`)
**SOQL:**
```sql
-- fields: sfy24__Incident__c, sfy24__Equipment__c
SELECT CALENDAR_YEAR(CreatedDate) yr, CALENDAR_MONTH(CreatedDate) mo, sfy24__Status__c status, COUNT(Id) n
FROM sfy24__Incident__c
WHERE CreatedDate = {period}
GROUP BY CALENDAR_YEAR(CreatedDate), CALENDAR_MONTH(CreatedDate), sfy24__Status__c
ORDER BY CALENDAR_YEAR(CreatedDate), CALENDAR_MONTH(CreatedDate)
```
**Present as:** matrix month by status (`New`, `Ongoing`, `Escalated`, `Finished`) with totals; chart: stacked bar per month. A second query grouped by `sfy24__Equipment__r.Name` gives incidents per machine.
**Notes:** the incident has no own date field: `CreatedDate` is the registration date. Resolution time cannot be computed (no closed date).

### 4. Incidents per machine, team or status, and recurring problems

**Ask like:** "which machine has the most incidents" · "are there recurring issues" · "incidents per team last quarter" · "incidents by status"
**Inputs:** `{period}` (default `LAST_N_DAYS:90`)
**SOQL (per machine):**
```sql
-- fields: sfy24__Incident__c, sfy24__Equipment__c
SELECT sfy24__Equipment__r.Name machine, COUNT(Id) n, MIN(CreatedDate) firstAt, MAX(CreatedDate) lastAt
FROM sfy24__Incident__c
WHERE CreatedDate = {period}
GROUP BY sfy24__Equipment__r.Name
ORDER BY COUNT(Id) DESC
LIMIT 50
```
**SOQL (recurring: same machine and subject more than once):**
```sql
-- fields: sfy24__Incident__c, sfy24__Equipment__c
SELECT sfy24__Equipment__r.Name machine, sfy24__Subject__c subject, COUNT(Id) n
FROM sfy24__Incident__c
WHERE CreatedDate = {period}
GROUP BY sfy24__Equipment__r.Name, sfy24__Subject__c
HAVING COUNT(Id) > 1
ORDER BY COUNT(Id) DESC
LIMIT 50
```
**Per team or status:** group by `sfy24__FromTeam__r.Name` or `sfy24__Status__c` instead of the machine.
**Present as:** columns Machine (or Team, Status), Incidents, First, Last; Total row. For recurring: Machine, Subject, Times.
**Notes:** do not alias aggregates `first` or `last` (reserved words). Subjects are free text, so the same problem written differently is not grouped: when the recurring query is empty, list the incidents of the top machine and point out subjects that look alike instead of saying there are no recurring problems. Incidents without a machine group as "(no machine)".

