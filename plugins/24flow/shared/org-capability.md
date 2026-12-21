# Which 24Flow apps are installed

Customers do not have every 24Flow app. Before answering with a skill, make sure its objects exist.

| App | Sentinel object | Needed by |
|---|---|---|
| 24Factory | `sfy24__ProductionOrder__c` | `production-orders`, `timesheets`, `teams-skills`, `team-status`, `incidents-equipment`, `reports`, and [identity.md](identity.md) |
| Scheduling for MTO | `sfy24__SchedMtoTeamCapacity__c` | team capacity load in `capacity`; it also adds the work schedule fields on `sfy24__Employee__c` and `sfy24__EmployeePlanning__c.sfy24__MainType__c` |
| 24Planning | `sfy24__DataSet__c` | `planned-work` |
| 24Checklist | `sfy24__Checklist__c` | `checklist-results` |

## How to check

1. If a query returns `INVALID_TYPE` or "sObject type ... is not supported" for an object a recipe needs, stop. Do not retry with guessed names.
2. When unsure, describe the sentinel object once per conversation and remember the result.
3. A field that is missing (`INVALID_FIELD`) can mean an older package version or missing field access. Leave that part out of the answer and say which field was not available.

## What to say

Name the app and the two possible causes, then offer what still works:

> "I can't find 24Factory data (no `sfy24__ProductionOrder__c`). Either the app is not installed in this org, or your user has no access to it. I can still help with planning or checklists if you use those."

People and teams ("me", "my team") need the 24Factory employee and team objects. Without them, say so and offer questions that do not need a person.
