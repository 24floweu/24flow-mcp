---
name: 24flow-identity
description: Resolves people and teams in 24Flow before querying other data. Covers "me" / "my" (current Salesforce user to employee), a person by name ("Jan Peeters"), my team(s) or team X (cell, cluster, resource), team members, team lead, parent cluster, manager and direct reports, and filtering time entries or operations by team. Use whenever a question names a person or team, says "my hours", "my team", "team Assembly", "who reports to", or needs an employee or team Id. Includes exact SOQL.
---

# 24flow identity

Resolve the person or team first, then query the data object with the result. Conventions: see `24flow-context` (namespace, read-only, ambiguity rule). All SOQL: [references/identity-queries.md](references/identity-queries.md).

## Model

- `sfy24__Employee__c`: a worker. Fields: Name, `sfy24__Firstname__c`, `sfy24__Lastname__c`, `sfy24__User__c` (lookup to User), `sfy24__Manager__c` (lookup to Employee).
- `sfy24__Team__c`: a team. `sfy24__Category__c` is `Cell`, `Cluster` or `Resource`. `sfy24__Parent_Team__c` points to the cluster. `sfy24__Team_Lead__c` is an Employee. `sfy24__DeveloperName__c` is the unique key.
- `sfy24__EmployeeTeam__c`: membership (Employee + Team). The Employee object has no team field in the generated reference; membership is only through this junction.
- Time entries and operation assignments carry the Employee, not the team. Filter by team through the junction (semi-join).

## Resolve "me"

1. Call the user-info tool for the current user Id.
2. Query the employee by `sfy24__User__c`. One row = done; use `Id` and Name for the next query.
3. Zero rows: the user has no employee record linked. Say: "Your Salesforce user is not linked to an employee, so I cannot show personal time or team data. An administrator can link it (Employee > User)." Offer team- or order-level questions that do not need an employee.

## Resolve a person by name

1. Split the text into tokens. Search Name, first/last name and linked user name (case-insensitive LIKE); see the query file.
2. Exactly one match: proceed and state "Employee: Jan Peeters".
3. Several: list candidates (Name, team via junction, email) and ask once which one. Do not guess.
4. None: retry with the longest token only; show near matches; if still none, say no employee matched and show what was tried.

## Resolve a team

1. Match `sfy24__Team__c` by Name or `sfy24__DeveloperName__c` (LIKE, case-insensitive). Prefer an exact name match when it exists.
2. Several partial matches and no exact one: list them (Name, Category) and ask once.
3. "Cluster X": a team whose category is `Cluster`; its cells are the teams with `sfy24__Parent_Team__r.Name = 'X'`. Include members of child teams unless the user says otherwise; state it.
4. "My team": the teams the current employee belongs to (junction). If several, use all of them and say which.

## Filtering other data by team

- Time entries, time off, planning: `sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE ...)`.
- Operations: direct field `sfy24__Operation__c.sfy24__Team__c` (the team that performs the operation). Do not use the junction for operations.
- Operations assigned to a person: `sfy24__Operation_Employee__c`.
- A semi-join cannot nest another semi-join or sit inside `OR`. For "my team's ..." resolve the team Ids first (one query), then inline them.

## Manager and direct reports

Direct reports of X: employees with `sfy24__Manager__c = X`. Manager of X: `sfy24__Manager__r.Name`. Indirect reports: repeat level by level (no recursion in SOQL); stop at 3 levels unless asked.
