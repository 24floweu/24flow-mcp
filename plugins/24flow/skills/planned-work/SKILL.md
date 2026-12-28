---
name: planned-work
description: Answers 24Planning questions (Bryntum timeline/Gantt planner) - what is planned for a team, employee or resource in a period, my planning, unplanned work, and how the planner is configured - which views (data sets) and datasources exist, which object and start/stop fields a view uses, who can see a view, my planner settings, saved filters, work schedules, holidays and validation flows. Discovers the configuration first, then queries the mapped event object. Use for "what is planned for team Assembly next week", "show my planning", "which planner views exist", "how is the Assembly planning configured".
---

# Planner: discover, then query

The planner stores **no events of its own**. Events live in whatever object the DataSource names in text. Never guess the object or fields: read the DataSource, then query.

Read and follow the [shared rules](../../shared/README.md). Data model: [24planning](../../shared/products/24planning/overview.md) (fields in [24planning fields](../../shared/products/24planning/fields.md)).

Configuration-only questions (views, datasources, settings, filters, schedules, highlights, rules): use the matching recipe in `reference/recipes.md` and stop.

## Steps for "what is planned"

### 1. Find the relevant DataSource(s)

Pick the first route that applies:

1. **By name**: user says "Assembly planning". Match DataSet name first, then DataSource name: `Name LIKE '%Assembly%'`. Use recipes "Data sets" and "Data sources of data set".
2. **By the user's settings** ("my planning"): `UserPlanningSettings__c` for the user gives the default DataSet per mode (recipe "My planner settings"). Use the TIMELINE row unless the user says Gantt.
3. **By object match**: user names a thing ("operations of team X"). Find DataSources whose `ObjectToSelect__c` or `ResourceObjectName__c` equals that object (for example `sfy24__Operation__c`, `sfy24__Team__c`).

If several DataSets or DataSources match, take them all when they are layers of one view. Ask one question only when two unrelated views match the same name. If none exist, say planning is not configured for that object and stop. If `CustomDataFactory__c` is set and the mapping fields are empty, say the data is produced by custom code and cannot be queried generically.

### 2. Read the mapping

Query the DataSource (recipe "Config detail of data source") and extract:

- event object `ObjectToSelect__c`
- `StartReference__c`, `StopReference__c` (or `DurationReference__c` when `Event_Scheduling_Type__c` = `DURATION`)
- `EventDisplayNameReference__c` (title)
- resource object `ResourceObjectName__c`, `ResourceDisplayNameReference__c`
- `Resource__c` and `HasMultipleResources__c` (see below)
- `Filter_JSON__c` / `Filter__c`
- resource-row display fields: DynamicField with `Type__c INCLUDES ('RESOURCE')`; event fields: `INCLUDES ('EVENT')`, ordered by `Order__c DESC`.

Resource link:
- `HasMultipleResources__c` = false: `Resource__c` is a lookup field **on the event object**. Filter and group by it.
- true: events reach resources through junction object `ResourceJunctionName__c`. Query the junction (fields `ResourceJunctionFromField__c` for the event, `Resource__c` for the resource) with the event period as parent filter, or query events with a child subquery on relationship `ResourceJunctionRelation__c`.

### 3. Build the dynamic SOQL

Template (event object `{obj}`, fields from the mapping):

```sql
SELECT Id, {title}, {start}, {stop}, {resource}, {resource}.Name
FROM {obj}
WHERE {start} < {periodEnd} AND ({stop} > {periodStart} OR {stop} = NULL)
  AND {resourceFilter} AND {datasourceFilter}
ORDER BY {resource}, {start}
LIMIT 200
```

Rules:
- **Overlap, never start only**: work belongs to the period when it starts before the period ends and ends after it starts, so work that is already running counts. Use explicit boundaries in the user's time zone, written in UTC ([soql-conventions.md](../../shared/soql-conventions.md)); for Date fields use `{start} <= {lastDay} AND {stop} >= {firstDay}`. Work without an end: show it with end "not set" when it starts in the period; when it started earlier, only say how many there are and that you cannot tell whether they still run.
- **Duration scheduling** (no stop field): SOQL cannot add a duration to a start, so select `{start}`, `{duration}` (minutes) and, when the object has one, its end field (`sfy24__End_Date__c` on `sfy24__Operation__c`) with `{start} < {periodEnd} AND {start} >= {periodStart minus 90 days}`, `ORDER BY {start} DESC`. End = start + duration, or the end field when the duration is empty. Keep the rows that end after `{periodStart}`, count the rows without any end, and say that the end is calculated and that work started more than 90 days earlier was not checked.
- Resource name: relationship name of `{resource}` is the field name with `__c` replaced by `__r` (`sfy24__Team__c` becomes `sfy24__Team__r.Name`; standard `OwnerId` becomes `Owner.Name`). If the display name field is not `Name`, use `ResourceDisplayNameReference__c` on the relationship.
- Filter to one resource: `{resource} = '{resourceId}'` after resolving the name with [identity.md](../../shared/identity.md) or a name lookup on `ResourceObjectName__c`.
- Include closed/done work only if the user asks. The planner shows what its filter returns, so apply the DataSource filter and do not add status filters of your own, but mention the status column.
- If a field in the mapping does not exist on the object (query error), report the misconfiguration; do not substitute another field.

### 4. Apply `Filter_JSON__c`

Format (same for `Resource_Filter_JSON__c`, `UnplannedWorkFilter__c`): a tree. A group has `isGroup`, `nextRowOperator` (`AND`/`OR` to the next sibling) and `rows`. A leaf row has `fieldName`, `operator`, `value`, `nextRowOperator`.

Example: `{"isGroup":true,"rows":[{"fieldName":"sfy24__Status__c","operator":"Equals","value":"New","nextRowOperator":"AND"}]}` means `sfy24__Status__c = 'New'`.

Operator to SOQL: Equals `=` (with `;` separated values `IN`), Does not Equal `!=` (`NOT IN`), Greater than `>`, Less than `<`, Greater than or Equals `>=`, Less than or Equals `<=`, Contains `LIKE '%v%'`, Does not Contain `(NOT field LIKE '%v%')`, In `IN ('a','b')` (value split on `;`), Not In `NOT IN`, True `= true`, False `= false`, Is null `= null`, Is not null `!= null`.

Handling:
- Flat tree (one group, rows joined by AND) with the operators above: translate and add to `WHERE`.
- Nested groups, OR chains, or unknown operators: apply the rows you can express safely only if the group is a pure AND; otherwise do not guess. Query without the filter and tell the user: "this datasource has a filter ({fieldName operator value} ...) that I did not apply, so results may include records the planner hides".
- Empty or null `Filter_JSON__c`: no event filter. Ignore legacy `Filter__c` unless populated; if it is, treat its text as a SOQL condition only when it is a simple `Field = 'Value'`.
- State in the answer which filters were applied.

### 5. Present

Group by resource, then by day. Markdown table per resource or one table with columns Resource | Day | Start | End | Event | Status (add one or two EVENT dynamic fields). Order by resource name, start. Show times in the user's time zone, state the period used ("Mon 15 Dec to Sun 21 Dec 2026"), the DataSet/DataSource used, and the record count; if the LIMIT was hit, say so and offer to narrow. For totals ("how many hours is team X booked"), use an aggregate query (`COUNT(Id)`, `SUM` of a duration field) instead of summing rows.

If several DataSources of one DataSet apply, run one query per DataSource and merge by resource; name the source in a column.

## Worked example A: operations per team (`sfy24__Operation__c`)

Question: "What is planned for team Assembly next week?"

1. Discover: DataSource with `ObjectToSelect__c = 'sfy24__Operation__c'` and `ResourceObjectName__c = 'sfy24__Team__c'`. Mapping found: start `sfy24__Start_Date__c`, stop `sfy24__End_Date__c`, resource `sfy24__Team__c`, title `sfy24__Subject__c`, `HasMultipleResources__c` = false.
2. Resolve team Assembly with [identity.md](../../shared/identity.md) (or `SELECT Id, Name FROM sfy24__Team__c WHERE Name LIKE '%Assembly%'`).
3. Query:
```sql
SELECT Name, sfy24__Subject__c, sfy24__Start_Date__c, sfy24__End_Date__c, sfy24__Status__c,
       sfy24__Team__r.Name, sfy24__Production_Order__r.Name
FROM sfy24__Operation__c
WHERE sfy24__Team__c = '{teamId}'
  AND sfy24__Start_Date__c < {periodEnd} AND (sfy24__End_Date__c > {periodStart} OR sfy24__End_Date__c = NULL)
ORDER BY sfy24__Start_Date__c
LIMIT 200
```
Add the DataSource filter. Present per day.

## Worked example B: operations per employee (`sfy24__Operation_Employee__c`)

Question: "What does Jan Peeters have planned tomorrow?"

1. Discover: DataSource with `ObjectToSelect__c = 'sfy24__Operation_Employee__c'`, `ResourceObjectName__c = 'sfy24__Employee__c'`. Mapping: start `sfy24__Planned_Start_Date__c` (or formula `sfy24__StartDate__c`), stop `sfy24__Planned_End_Date__c` (or `sfy24__EndDate__c`), resource `sfy24__Employee__c`, title `sfy24__EventName__c`. Use exactly what the DataSource says.
2. Resolve the employee with [identity.md](../../shared/identity.md).
3. Query:
```sql
SELECT Name, sfy24__EventName__c, sfy24__Planned_Start_Date__c, sfy24__Planned_End_Date__c,
       sfy24__Employee__r.Name, sfy24__Operation__r.Name, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Team__r.Name
FROM sfy24__Operation_Employee__c
WHERE sfy24__Employee__c = '{employeeId}'
  AND sfy24__Planned_Start_Date__c < {periodEnd} AND (sfy24__Planned_End_Date__c > {periodStart} OR sfy24__Planned_End_Date__c = NULL)
ORDER BY sfy24__Planned_Start_Date__c
LIMIT 200
```
For "my planning", resolve the current user to their Employee (`sfy24__Employee__c.sfy24__User__c = '{userId}'`) via [identity.md](../../shared/identity.md).

## Notes

- Capacity: when a team or employee is asked "is X overbooked", use the DataSource capacity mapping (`ResourceCapacity*Reference__c`) only if set; otherwise report planned duration versus the expected hours of the resource ([expected-hours.md](../../shared/expected-hours.md) for 24Factory employees; `capacity` recipe 3 for team capacity) and state the assumption.
- Time off and highlights are separate DataSources or `TimeHighlight__c` rows; query them only when asked.
