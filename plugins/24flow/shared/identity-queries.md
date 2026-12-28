# Identity queries

Replace `<userId>`, `<employeeId>`, `<teamId>`, `<name>`, `<token>` with literal values. Escape single quotes in names. Objects used: Employee, Team, EmployeeTeam, Time_Entry, Operation (see [24factory](products/24factory/overview.md)); describe an object in the org with the Salesforce connector's schema tool for other fields.

## Me

```sql
-- fields: sfy24__Employee__c
SELECT Id, Name, sfy24__Email__c, sfy24__Manager__r.Name, sfy24__User__r.TimeZoneSidKey FROM sfy24__Employee__c WHERE sfy24__User__c = '<userId>'
```

When the user-info tool returns a username instead of an Id, use `WHERE sfy24__User__r.Username = '<username>'`.

### Time zone

Read it once per conversation, before the first query that uses today, this week or a time of day. With "me": the `Me` query above returns it. Without an employee (or when "me" is not needed): `SELECT TimeZoneSidKey FROM User WHERE Id = '<userId>'` (or `Username = '<username>'`), for the user signed in to the connection. Always run it before showing or filtering on a time; use `SELECT TimeZoneSidKey FROM Organization` only when it returns nothing, and say so.

`<userId>` comes from the user-info tool. Multiple rows should not happen; if they do, list them and ask. Zero rows: user not linked to an employee (see SKILL.md).

My teams:

```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Team__c
SELECT sfy24__Team__c, sfy24__Team__r.Name, sfy24__Team__r.sfy24__Category__c, sfy24__Team__r.sfy24__Team_Lead__r.Name
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Employee__r.sfy24__User__c = '<userId>'
ORDER BY sfy24__Team__r.Name
```

## Person X by name

Two-token name ("Jan Peeters"): `<first>` = Jan, `<last>` = Peeters. LIKE is case-insensitive.

```sql
-- fields: sfy24__Employee__c
SELECT Id, Name, sfy24__Email__c, sfy24__User__r.Name
FROM sfy24__Employee__c
WHERE Name LIKE '%<name>%'
   OR (sfy24__Firstname__c LIKE '%<first>%' AND sfy24__Lastname__c LIKE '%<last>%')
   OR (sfy24__Firstname__c LIKE '%<last>%' AND sfy24__Lastname__c LIKE '%<first>%')
   OR sfy24__User__r.Name LIKE '%<name>%'
ORDER BY Name LIMIT 20
```

Single token: use `Name LIKE '%<token>%' OR sfy24__Lastname__c LIKE '%<token>%' OR sfy24__Firstname__c LIKE '%<token>%'`.

Disambiguation: when more than one row, show Name and email and ask once. To show their teams, query the junction for the candidate Ids:

```sql
-- fields: sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Team__r.Name FROM sfy24__EmployeeTeam__c WHERE sfy24__Employee__c IN ('<id1>', '<id2>') ORDER BY sfy24__Employee__r.Name
```

No match: retry with the longest token, then show near matches:

```sql
-- fields: sfy24__Employee__c
SELECT Name FROM sfy24__Employee__c WHERE Name LIKE '%<token>%' ORDER BY Name LIMIT 10
```

## Employee without user link

```sql
-- fields: sfy24__Employee__c
SELECT Id, Name FROM sfy24__Employee__c WHERE sfy24__User__c = NULL ORDER BY Name LIMIT 200
```

Explain: this employee has no Salesforce user; their data is still found by Employee, but "my ..." questions work only for linked users. Searching by `sfy24__User__r.Name` will not find them; search by Employee Name.

## Team X

```sql
-- fields: sfy24__Team__c
SELECT Id, Name, sfy24__Category__c, sfy24__DeveloperName__c, sfy24__Parent_Team__r.Name, sfy24__Team_Lead__r.Name
FROM sfy24__Team__c
WHERE Name LIKE '%<name>%' OR sfy24__DeveloperName__c LIKE '%<name>%'
ORDER BY Name LIMIT 20
```

Prefer a row whose Name equals the input (case-insensitive). Category values: `Cell`, `Cluster`, `Resource`.

Team members:

```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Employee__c
SELECT sfy24__Employee__r.Name, sfy24__Employee__r.sfy24__Email__c
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c = '<teamId>'
ORDER BY sfy24__Employee__r.Name LIMIT 200
```

Same by team name (no Id lookup needed): `WHERE sfy24__Team__r.Name = '<name>'`.

Team lead of a team: `sfy24__Team_Lead__r.Name` in the Team query above. Teams led by a person:

```sql
-- fields: sfy24__Team__c
SELECT Name, sfy24__Category__c FROM sfy24__Team__c WHERE sfy24__Team_Lead__c = '<employeeId>' ORDER BY Name
```

## Cluster (parent team) questions

Cells of cluster X:

```sql
-- fields: sfy24__Team__c
SELECT Id, Name, sfy24__Category__c, sfy24__Team_Lead__r.Name FROM sfy24__Team__c WHERE sfy24__Parent_Team__r.Name = '<name>' ORDER BY Name
```

Members of cluster X including its direct child teams:

```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Team__c
SELECT sfy24__Employee__r.Name, sfy24__Team__r.Name
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__r.Name = '<name>' OR sfy24__Team__r.sfy24__Parent_Team__r.Name = '<name>'
ORDER BY sfy24__Team__r.Name, sfy24__Employee__r.Name LIMIT 200
```

Deeper hierarchies (3+ levels): add `sfy24__Team__r.sfy24__Parent_Team__r.sfy24__Parent_Team__r.Name = '<name>'` as another OR term (up to 5 parent levels).

## My team members

Employees who share a team with me, in one query (single-level semi-join; no nesting):

```sql
-- fields: sfy24__EmployeeTeam__c
SELECT sfy24__Team__r.Name, sfy24__Employee__r.Name
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c IN (SELECT sfy24__Team__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Employee__r.sfy24__User__c = '<userId>')
ORDER BY sfy24__Team__r.Name, sfy24__Employee__r.Name LIMIT 200
```

Group by team in the answer; omit the user themself unless the user asks for the whole team.

## Manager and direct reports

```sql
-- fields: sfy24__Employee__c
SELECT Name, sfy24__Email__c FROM sfy24__Employee__c WHERE sfy24__Manager__c = '<employeeId>' ORDER BY Name LIMIT 200
```

My direct reports without resolving my employee Id first:

```sql
-- fields: sfy24__Employee__c
SELECT Name, sfy24__Email__c FROM sfy24__Employee__c WHERE sfy24__Manager__r.sfy24__User__c = '<userId>' ORDER BY Name LIMIT 200
```

My manager: `SELECT sfy24__Manager__r.Name FROM sfy24__Employee__c WHERE sfy24__User__c = '<userId>'`.

Second level (reports of reports): `WHERE sfy24__Manager__r.sfy24__Manager__r.sfy24__User__c = '<userId>'`.

## Filtering other objects by team (semi-join)

Time entries of team X this week (all time entries have an Employee; running entries excluded from the sum):

```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__Duration_Hours__c) hrs
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = THIS_WEEK AND sfy24__Stop__c != NULL
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__r.Name = '<name>')
GROUP BY sfy24__Employee__r.Name
ORDER BY sfy24__Employee__r.Name
```

Time entries of my teams: first run "My teams" and inline the Team Ids:

```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__Duration_Hours__c) hrs
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = THIS_WEEK AND sfy24__Stop__c != NULL
  AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c IN ('<teamId1>', '<teamId2>'))
GROUP BY sfy24__Employee__r.Name
ORDER BY sfy24__Employee__r.Name
```

Operations of team X use the direct field (not the junction):

```sql
-- fields: sfy24__Operation__c
SELECT Name, sfy24__Subject__c, sfy24__Status__c, sfy24__Production_Order__r.Name, sfy24__Start_Date__c, sfy24__End_Date__c
FROM sfy24__Operation__c
WHERE sfy24__Team__r.Name = '<name>' AND sfy24__Status__c IN ('New', 'In Progress', 'On Hold')
ORDER BY sfy24__Start_Date__c LIMIT 200
```

Rules: a semi-join subquery selects one Id/lookup field; it cannot contain another subquery and cannot be combined with `OR` at the same level; keep it as an `AND` term. To exclude a team use `NOT IN (SELECT ...)` the same way.
