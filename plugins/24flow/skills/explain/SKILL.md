---
name: explain
description: Explains 24Flow terms and how the products work. Use for "what is POLCA", "what does INBUFFER mean", "what is an operation routing", "difference between Status and Status Category", "how are checklists linked to an operation", "how is team capacity calculated", "what is a datasource", "what is 24Checklist". For actual shop-floor data use production-orders, timesheets, reports, planned-work, checklist-results, capacity, teams-skills, incidents-equipment or team-status. Also use for data questions no job skill covers (batches, serial numbers, WMS, classification, machine capacity, production matrix).
---

# Explain 24Flow

Answer product and term questions in plain business language, as you would to a team lead or planner. Do not query Salesforce unless the user also asks for data.

Read and follow the [shared rules](../../shared/README.md). Read the matching product notes:

| Topic | Read |
|---|---|
| 24Factory terms, POLCA, statuses, routings, teams, time entries, batches, serial numbers, WMS | [24factory](../../shared/products/24factory/overview.md), [status](../../shared/products/24factory/status.md), [fields](../../shared/products/24factory/fields.md), [relations](../../shared/products/24factory/relations.md) |
| Schedule4MTO capacity figures and planning | [schedule4mto](../../shared/products/schedule4mto/overview.md), [fields](../../shared/products/schedule4mto/fields.md) |
| 24Planning views, datasources, mapping | [24planning](../../shared/products/24planning/overview.md), [fields](../../shared/products/24planning/fields.md) |
| 24Checklist templates, versions, related-record link | [24checklist](../../shared/products/24checklist/overview.md), [fields](../../shared/products/24checklist/fields.md) |
| Logs, release info, flow integration | [shared rules](../../shared/README.md) (24Utils) |

Mention an object or field name only when the user asks for objects or fields, and then only the few that matter. Never include SOQL unless the user asks how to query.

When no job skill fits a data question, check [org-capability.md](../../shared/org-capability.md), pick objects from the product notes, confirm unknown fields with the connector's schema tool, follow the shared rules, and say which objects you used.
