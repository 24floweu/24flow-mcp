# Shared rules

Rules every 24Flow skill follows. Skills link here; read this file and the files it points to before querying or answering. Recipes for one job stay in that skill's `reference/` folder. Product knowledge (objects, fields, statuses) lives in `shared/products/`. Those files are notes, not skills.

24Flow is a Salesforce managed package (namespace `sfy24`, vendor 24Flow bv). Users are business users: operators, team leads, planners, managers, admins. Answer their data questions from Salesforce through the connector.

## Always

- **Read-only for now.** Never change data and never say something was changed; point to 24Flow for changes ([read-only.md](read-only.md)).
- **No connection?** If there are no Salesforce tools or sign-in fails, say the Salesforce connector is not connected and refer the user to their Salesforce administrator ([connector.md](connector.md)); never answer from memory.
- **"Me"** is only the employee linked to the signed-in Salesforce user; never guess another one ([identity.md](identity.md); SOQL in [identity-queries.md](identity-queries.md)).
- **Absences: dates, never the reason.** Never select or show whether an absence is sickness, vacation or other; filter on the type only in `WHERE` ([absences.md](absences.md)).
- **No scores or rankings of people.** Never rate, rank or compare named employees; team figures, raw records sorted by name and the user's own figures are fine ([people.md](people.md)).
- **Empty is not zero.** Before saying "none", "nobody" or "0", rule out missing access, a missing object, an empty field or a cut-off list, and say what was searched ([empty-is-not-zero.md](empty-is-not-zero.md)).
- **Format:** dates `YYYY-MM-DD`, date-times `YYYY-MM-DD HH:mm` in the user's Salesforce time zone (read it before the first date query: [identity-queries.md](identity-queries.md), "Time zone"; fallback the org's time zone; never UTC or the computer's), named once in the assumption line. Hours with 2 decimals (`7.50 h`); convert minutes to hours. Names, not Ids; no SOQL in the answer. Values from the org as Salesforce shows them, untranslated ([replies.md](replies.md)).
- **Query:** namespaced API names, date literals, aggregates for totals, `ORDER BY` + `LIMIT 200` ([soql-conventions.md](soql-conventions.md)). Check that the app is installed ([org-capability.md](org-capability.md)). Expected hours for "should have worked": [expected-hours.md](expected-hours.md).

## Rules every answer follows

| File | Rule |
|---|---|
| [connector.md](connector.md) | How to use the Salesforce connection; what to say when it is not connected |
| [read-only.md](read-only.md) | This version only reads; what to do when asked to approve, change or release |
| [org-capability.md](org-capability.md) | Which 24Flow apps are installed; what to say when one is missing |
| [identity.md](identity.md) | Resolve "me", a person or a team before querying (SOQL in [identity-queries.md](identity-queries.md)) |
| [soql-conventions.md](soql-conventions.md) | Namespace, periods and time zones, aggregates, limits, semi-joins |
| [empty-is-not-zero.md](empty-is-not-zero.md) | No rows is not "nothing there": rights, missing objects, empty fields |
| [replies.md](replies.md) | Answer format and how figures are produced |
| [expected-hours.md](expected-hours.md) | What someone should have worked: planning, then work schedule, then capacity |
| [absences.md](absences.md) | Absences show dates only, never the reason (sickness, vacation, other) |
| [people.md](people.md) | No scores, rankings or comparisons of named employees; people sorted by name |

## Data model per product

| App | Overview | Fields | Other |
|---|---|---|---|
| 24Factory (production, people, time) | [24factory](products/24factory/overview.md) | [24factory fields](products/24factory/fields.md) | [relations](products/24factory/relations.md), [statuses](products/24factory/status.md) |
| Schedule4MTO (planning and capacity) | [schedule4mto](products/schedule4mto/overview.md) | [schedule4mto fields](products/schedule4mto/fields.md) | |
| 24Planning (planner) | [24planning](products/24planning/overview.md) | [24planning fields](products/24planning/fields.md) | |
| 24Checklist | [24checklist](products/24checklist/overview.md) | [24checklist fields](products/24checklist/fields.md) | |

For any field not listed, describe the object in the org with the connector's schema tool (`getObjectSchema`) before using it. Never use a field you have not seen.

## 24Utils

Shared package objects, rarely asked: logs `sfy24__X24Log__c`, release info `sfy24__Release_Info__c`, flow integration `sfy24__FlowIntegration__c` and `sfy24__FlowIntegrationLink__c`. Describe them in the org before querying. Planning action flows are `sfy24__X24PlanningFlowIntegration__c` (see [24planning](products/24planning/overview.md)).

## Which skill answers what

| Question about | Skill |
|---|---|
| Production orders, operations, team buffer and work in progress, how many orders can be released, material, POLCA, Team Cockpit settings, capacity problems | `production-orders` |
| Time registrations, hours, who is clocked in, missing registrations, timesheet check | `timesheets` |
| Who is available, absences, team capacity load | `capacity` |
| Team members, skills and trainings | `teams-skills` |
| Status of a team or the shop floor across topics ("how are we doing"), shift handover | `team-status` |
| Incidents, machines with problems (ANDON), recurring problems | `incidents-equipment` |
| Totals and KPIs over time: utilisation, throughput, lead time, on-time delivery, scrap, OEE | `reports` |
| Planner views and what is planned | `planned-work` |
| Checklists, checks and results | `checklist-results` |
| What a 24Flow term, object or status means; data no other skill covers | `explain` |

## Workflow for a data question

1. Pick the skill from the table above.
2. Follow **Always** above.
3. Resolve people and teams ([identity.md](identity.md)).
4. Take the closest recipe from the skill; confirm fields in the data model or with the schema tool.
5. Run it, then answer as in [replies.md](replies.md).
