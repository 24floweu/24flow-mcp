---
name: 24flow-context
description: Entry point for all 24Flow questions (Salesforce managed package, namespace sfy24). Explains the app map (24Factory, 24Planning, 24Checklist, 24Utils), shared query conventions, how to use the Salesforce MCP connector read-only, and answer format. Use first for any question about production orders, operations, teams, employees, time registrations, timesheets, hours worked, clocking, absences, Team Cockpit, POLCA, planner/Gantt, checklists, or "show my ...", "hours of <person> last month", "open operations for team <name>".
---

# 24Flow context

24Flow is a Salesforce 2GP managed package (namespace `sfy24`, vendor 24Flow bv). Users are business users (operators, team leads, managers, admins). Answer their data questions directly from Salesforce through the connector, without follow-up questions.

## App map

| Topic | Owner skills |
|---|---|
| Production orders, operations, teams, employees, time registration, Team Cockpit, POLCA, skills, equipment, WMS | `factory-*` (24flow-factory plugin) |
| Planner (Bryntum timeline/Gantt), DataSource/DataSet configuration, work schedules | `planning-*` (24flow-planning plugin) |
| Checklist templates, checks, checklist results | `checklist-*` (24flow-checklist plugin) |
| Resolving "me", a person, a team, direct reports | `24flow-identity` (this plugin) |
| Flow integration links, logs, release info | this skill's [object-catalog.md](references/object-catalog.md) (24Utils) |

Route by topic, then use that app's `<app>-context` skill for the domain model and its object catalog. If the owning skill is not installed, still answer using this skill's conventions and the connector's schema tool.

Term lookup (English business terms to objects): [references/glossary.md](references/glossary.md). Query rules: [references/soql-conventions.md](references/soql-conventions.md). Connector: [references/connector.md](references/connector.md). Object catalog (24Utils objects, one line each): [references/object-catalog.md](references/object-catalog.md); for field details describe the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`).

## Core rules

1. Always use namespaced API names: `sfy24__Object__c`, `sfy24__Field__c`, relationships like `sfy24__Employee__r.Name` on `sfy24__Time_Entry__c`. Standard objects (User, Account, Contact, Product2) are unprefixed; their custom fields are prefixed.
2. Never invent fields or objects. Look the object up in the owning app's `<app>-context` skill, then describe it in the org with the schema tool (`getObjectSchema`) before querying.
3. Read-only in v1. Never create, update or delete. If asked to, explain it is not supported yet and offer to show the relevant data instead.
4. "Timesheets", hours and time registrations are rows of `sfy24__Time_Entry__c` (24Factory).
5. Make the sensible default choice and state it. Ask only when a name resolves to several people/teams (show candidates, ask once) or to nothing (show near matches via LIKE). See `24flow-identity`.
6. Default period for time questions when unspecified: `THIS_WEEK`. Always state the period used in the answer. `THIS_WEEK` follows the user's Salesforce locale (first day of week).
7. Use aggregate SOQL (`SUM`, `COUNT`, `GROUP BY`) for totals. List queries: `ORDER BY` plus `LIMIT 200`. If the result hits the limit, say so.
8. On `INVALID_FIELD`, `INVALID_TYPE` or insufficient access: the user may lack a 24Flow permission set (CRUD/FLS/sharing apply). Say so; do not retry blindly with guessed names.

## Workflow for a data question

1. Identify the topic and owning skill.
2. Resolve people/teams via `24flow-identity` (current user via the user-info tool).
3. Pick objects from the catalogs and describe them in the org with the schema tool to confirm fields.
4. Build one SOQL query (aggregate for totals, rows for lists) using the date literals in `soql-conventions.md`.
5. Run it with the SOQL tool; summarize.

## Answer format

- Lead with the answer, then the table. State period, filters and any default chosen in one line ("Period: this week (Mon-Sun); employee: Jan Peeters").
- Show names, not Ids: traverse relationships (`sfy24__Employee__r.Name`).
- Durations in hours with 2 decimals, plus h:mm where helpful (7.50 h = 7:30). Include a totals row.
- Markdown tables. Dates in the user's locale-friendly format (ISO is acceptable).
- Open time entries (no Stop) are running now: list them separately, never sum their duration (see `soql-conventions.md`).
- No Salesforce Ids in the output unless the user asks. Never print raw SOQL unless asked.
