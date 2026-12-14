# Connector usage (Salesforce hosted MCP, read-only)

Data access goes through Salesforce's hosted MCP server `sobject-reads`, signed in as the user. Object permissions, field-level security and sharing apply: users only see what their Salesforce access allows.

## Tools by capability

Names below are the usual Salesforce names; verify against the tool list at runtime (Copilot clients may rename them).

| Capability | Typical name | Use for |
|---|---|---|
| Run SOQL | `soqlQuery` | All data questions (aggregates, lists, semi-joins) |
| Describe object | `getObjectSchema` | Verify field API names, types and picklist values before querying |
| Text search | `find` (SOSL) | Fuzzy lookup of a person/team/order when the name is unknown |
| Current user | `getUserInfo` | Resolve "me": returns the user Id and name |
| Related records | `getRelatedRecords` | Child records of a known record Id |
| Recent records | `listRecentSobjectRecords` | Rarely needed |

If a tool name differs, pick by capability. If the SOQL tool is missing, tell the user the connector is not connected correctly.

## Rules

- Read-only: the server has no write tools. Never promise changes. If asked to create/update/delete or "book/start/stop time", say writing is not supported yet.
- One query per question when possible; prefer aggregates to rows.
- Do not echo Ids; show names.
- Do not query objects unrelated to the question.

## Current user

Call the user-info tool, take the user Id, then resolve the employee (see `24flow-identity`). If the user has no employee record, say so.

## Connector not connected or failing

- Tools absent, or authentication error: tell the user the Salesforce connector is not connected. In claude.ai: Customize > Connectors > connect Salesforce with their own login. If the connector does not exist, an organization admin must add it (Organization settings > Connectors) following the admin runbook `ai/docs/salesforce-mcp-setup.md`.
- Login works but no data / server error: the MCP server may not be activated in the org (admin: Setup > MCP Servers).
- `INVALID_FIELD` / `INVALID_TYPE` / empty results for data that should exist: the user probably lacks a 24Flow permission set or field access. Explain; do not guess field names.
- Empty result: report it plainly with the filters and period used ("No time entries for Jan Peeters this week").
