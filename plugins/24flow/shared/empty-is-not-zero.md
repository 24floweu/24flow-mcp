# Empty is not zero

The most common way a 24Flow answer is confidently wrong: a query returns nothing, and the answer reports that as a fact about the shop floor ("nobody registered time", "no incidents for team Welding") while the cause is in the data or the access.

## The rule

**Before reporting "none", "nobody" or "0", ask what else could make the result empty. If you cannot rule it out, say what was searched and what the likely cause is, instead of reporting an absence.**

## Causes seen in 24Flow orgs

| Cause | Example | What to do |
|---|---|---|
| The user may not see the records | the connector runs as the user; sharing hides colleagues' time entries | say "you may only see entries shared with you", not "nobody registered" |
| The object is not installed | `INVALID_TYPE` on `sfy24__Time_Off__c` or `sfy24__SchedMtoTeamCapacity__c` | see [org-capability.md](org-capability.md); answer from the other sources and say which one was missing |
| The field is not filled in this org | `sfy24__EmployeePlanning__c.sfy24__Date__c` empty on every record; `sfy24__CapacityRenewableDaily__c` empty on most employees | filter on a field that is filled (`PlannedStart__c`); when a value is missing, say "not set", never treat it as 0 |
| The record is linked another way | incidents raised on a machine have no operation team, so a filter on the operation's team finds none | follow the order in the data model (for incidents: `FromTeam__c`, then equipment, then operation) |
| The period cuts the record off | a planning record that starts before the period does not match `PlannedStart__c = LAST_WEEK` | use an overlap test with start and end (see [soql-conventions.md](soql-conventions.md)) |
| A text value differs from the guess | `Time_Off__c.Type__c` is free text; "Vacation" may be stored as "Holiday" | read the distinct values first, then filter |
| The list was cut | exactly 200 rows returned | say the list is cut and offer a narrower period; never count from a capped list |

## How to say it

- Name the filters and the period: "No time entries for Jan Peeters this week (Mon 15 – Sun 21 Dec)."
- If a cause above is likely, add it in one line: "Your user may not see entries of other teams."
- For "missing" checks (missing registrations, missing timesheets): a person counts as missing only when the data that would show them present was readable.
