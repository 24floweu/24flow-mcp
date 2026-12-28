# SOQL conventions for 24Flow

## Names and namespace

- Custom objects/fields: `sfy24__` prefix and `__c`; relationships end in `__r` (e.g. `sfy24__Employee__r.Name` on `sfy24__Time_Entry__c`). Standard fields (`Id`, `Name`, `CreatedDate`, `OwnerId`) are unprefixed.
- Standard objects: `User`, `Account`, `Contact`, `Product2` unprefixed; custom fields on them prefixed (e.g. `Account.sfy24__Contact_Person__c`).
- Platform events (`__e`) and custom metadata (`__mdt`) are not useful for user data questions; ignore unless asked.
- Verify every field by describing the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`); the key objects are described in `shared/products/` (see [README.md](README.md)).

## Date literals

Use literals on DateTime fields (`sfy24__Start__c`), not computed strings:
`TODAY`, `YESTERDAY`, `THIS_WEEK`, `LAST_WEEK`, `THIS_MONTH`, `LAST_MONTH`, `LAST_N_DAYS:n`, `THIS_YEAR`, `LAST_YEAR`.

- **Weeks run Monday to Sunday, with explicit boundaries.** Never put `THIS_WEEK`, `LAST_WEEK` or `NEXT_WEEK` in a query, also when a skill or recipe names them: they start on Sunday for some users, so the figures would not match the dates in the answer. Write `{field} >= {periodStart} AND {field} < {periodEnd}` instead.
- Date-only fields (`sfy24__Date__c`) use the same literals.
- A range: `sfy24__Start__c >= 2026-12-01T00:00:00Z AND sfy24__Start__c < 2026-12-08T00:00:00Z`. DateTime literals are UTC; day boundaries can differ from the user's time zone. Prefer literals when possible.
- Default period for time questions: `THIS_WEEK`; state it.

## Records with a start and an end (planning, absences, operations)

A record belongs to a period when it **overlaps** it: it starts before the period ends and ends after the period starts.

- With explicit boundaries: `sfy24__PlannedStart__c < {periodEnd} AND sfy24__PlannedEnd__c > {periodStart}`. This is the safe form; use it for absences and other records that can span several days.
- A date literal on both sides (`sfy24__PlannedStart__c <= NEXT_WEEK AND sfy24__PlannedEnd__c >= NEXT_WEEK`) can miss records: tested on Employee Planning, it returned 0 rows where the explicit range returned 28. Prefer explicit boundaries.
- `{periodStart}` / `{periodEnd}` are the period's boundaries in the user's time zone ([replies.md](replies.md), "Dates and times"), written in UTC (`2026-12-07T23:00:00Z` for Monday 8 December 00:00 in Brussels).

## Aggregates

Prefer aggregates over fetching rows:

```sql
-- fields: sfy24__Time_Entry__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__Duration_Hours__c) hrs, COUNT(Id) n
FROM sfy24__Time_Entry__c
WHERE sfy24__Start__c = THIS_WEEK AND sfy24__Stop__c != NULL
GROUP BY sfy24__Employee__r.Name
ORDER BY sfy24__Employee__r.Name
```

- Alias aggregates (`hrs`); results come back as `hrs`, `n`.
- `GROUP BY` on a relationship field (`sfy24__Employee__r.Name`) is allowed.
- `SUM` works on formula fields such as `sfy24__Duration_Hours__c`.
- Use `GROUP BY ROLLUP` only if the user asks for subtotals; otherwise compute the totals row from the grouped result.

## Open time entries gotcha

`sfy24__Duration_Hours__c` is a formula `(Stop - Start) * 24` with blanks treated as zero. For a running entry (`sfy24__Stop__c = NULL`) the value is meaningless (large negative). Always add `sfy24__Stop__c != NULL` to duration sums, and list running entries separately with `sfy24__Stop__c = NULL`.

## Limits and ordering

- List queries: `ORDER BY <field> LIMIT 200`. If exactly 200 rows return, say the list was truncated and offer a narrower filter.
- Aggregate queries are not limited to 200 but return at most 2000 groups.
- Always ORDER BY something meaningful (`sfy24__Start__c DESC`, `Name`).

## Relationship traversal

- Child-to-parent up to 5 levels (`sfy24__Operation__r.sfy24__Production_Order__r.sfy24__Product__r.Name`). Keep it shallow.
- Parent-to-child subqueries (`(SELECT ... FROM sfy24__Time_Entries__r)`) use the child relationship name listed under "Child relationships" in the reference (e.g. `sfy24__Time_Entries__r` on Employee). Prefer querying the child object directly.
- Polymorphic fields are not used by 24Flow core objects; relationships are explicit lookups.

## Semi-joins ("for team X")

Time entries and operation assignments have no team field; filter through the junction:

```sql
-- fields: sfy24__Time_Entry__c, sfy24__EmployeeTeam__c
SELECT Id FROM sfy24__Time_Entry__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__r.Name = 'Assembly')
```

Semi-join rules: the subquery selects exactly one Id/lookup field; it cannot nest another semi-join; it cannot be combined with `OR` in the same WHERE; `NOT IN` is an anti-join with the same limits. For nested needs (my teams, then their members) run two queries and inline the Ids, or select from the junction directly. Patterns: [identity.md](identity.md) references.

## Text-stored Ids

Some fields hold record Ids as text, not lookups:
- `sfy24__ChecklistResult__c.sfy24__RelatedRecord__c` (Text 40) and `sfy24__Checklist_Data__c.sfy24__Related_Record__c`: the target record Id (operation, production order, ...). Cannot traverse; query the target object in a second step with `WHERE Id IN (...)`. Compare with the 18-char Id; if the text holds 15 characters, try both.

## Restricted picklists

Many picklists are restricted: only the exact API values work, case-sensitive. Examples: `sfy24__Operation__c.sfy24__Status__c` in (`New`, `In Progress`, `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled`); `sfy24__Status_Category__c` uses `InProgress`, `OnHold`, `CannotComplete` (no spaces); `sfy24__ProductionOrder__c.sfy24__ProductionOrder_Status__c` in (`Scheduled`, `Released`, `In_Progress`, `Done`); `sfy24__Team__c.sfy24__Category__c` in (`Cell`, `Cluster`, `Resource`). Read the values from the object reference's field table; a value shown as `API (Label)` must be queried by the API value. Never guess a value.

## Text matching

`LIKE` is case-insensitive in SOQL: `Name LIKE '%peeters%'`. Escape single quotes (`O\'Brien`). Wildcards `%` and `_`.
