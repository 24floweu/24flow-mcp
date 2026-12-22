# Salesforce hosted MCP: admin runbook for 24Flow AI plugins

This version is read-only. Skills describe the sfy24 data model; all data access goes through Salesforce's hosted `sobject-reads` MCP server, as the signed-in user. Writable servers (SObject Mutations, SObject All, Headless 360) may be supported later, once skills can change data safely.

**Claude (web, desktop, Claude Code):** follow [claude-mcp-setup.md](claude-mcp-setup.md). This runbook covers the Copilot clients and background for developers.

## Prerequisites

- Enterprise, Performance, Unlimited or Developer Edition (hosted MCP GA since April 2026). Lower editions: check Setup > MCP Servers.
- Salesforce admin to do the org setup. Government Cloud: confirm availability with Salesforce (verify).
- M365 Copilot with Copilot Studio, or GitHub Copilot (VS Code). GitHub Copilot Business/Enterprise: org policy "MCP servers in Copilot" must be enabled.
- 24Flow (namespace `sfy24`) installed; users have its permission sets so FLS/sharing expose the fields.
- Clients must support native OAuth over HTTP. `mcp-remote` is not supported.

## Salesforce org setup

Same as Part 1 of [claude-mcp-setup.md](claude-mcp-setup.md): assign **Manage Headless Toolkit**, activate **SObject Reads**, copy the Server URL, register an agent in the Headless Toolkit and copy its Consumer Key and Consumer Secret. Differences for Copilot:

- Redirect URL of the agent:
  - Copilot Studio: the redirect URL Copilot Studio generates (add after creating the tool, see below)
  - VS Code / GitHub Copilot: not documented in the pages read (verify; check the error `redirect_uri_mismatch`)
- Agents registered in the Headless Toolkit require the Consumer Secret (`isConsumerSecretOptional = false`, seen in a test org, Dec 2026). Every client needs both Consumer Key and Consumer Secret.
- Since 8 Dec 2026 a manually created External Client App can no longer get the `mcp_api` scope for new connections; existing ones keep working until 8 Dec 2027.
- Production orgs: hosted MCP calls are billed (usage-based). Developer Edition, sandboxes and scratch orgs are for testing.

## Microsoft 365 Copilot / Copilot Studio

No native Agent Skills loading; MCP only (verify skills support).
1. Copilot Studio > agent > Tools > Add a tool > Model Context Protocol (custom MCP server).
2. URL: the org's Server URL from Setup > MCP Servers.
3. Authentication: OAuth 2.0 > Manual. Client ID/Secret = the registered agent's Consumer Key/Secret. Authorization URL `https://login.salesforce.com/services/oauth2/authorize`; Token and Refresh URL `https://login.salesforce.com/services/oauth2/token`; Scopes `mcp_api refresh_token`.
4. Copy the generated redirect URL ("Save your redirect URL") before Next; paste it as a redirect URL of the registered agent (use a temporary placeholder callback while registering the agent). Wait up to ~30 min.
5. Create connection, sign in, enable only read tools.
- Known: users may be re-prompted when the access token expires (single report, verify).
- Alternative described by a third party: custom connector via `pac connector create` with `identityProvider: SalesforceV2` (not officially documented).
- Publishing the agent to M365 Copilot: per Microsoft channel docs.

## GitHub Copilot

VS Code, workspace `.vscode/mcp.json` (also user-profile `mcp.json`). Ready snippet (also in `adapters/github-copilot/mcp.json`):

```json
{
  "servers": {
    "salesforce": {
      "type": "http",
      "url": "https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads",
      "oauth": {
        "clientId": "YOUR_EXTERNAL_CLIENT_APP_CONSUMER_KEY"
      }
    }
  }
}
```

- `clientId`: the Consumer Key of the registered agent. Replace the URL with the org's Server URL from Setup > MCP Servers.
- Consumer Secret: use "Set Client Secret" (CodeLens above `oauth.clientId`); it is stored in VS Code secret storage, not the file.
- Newer Copilot harness (workspace-root `.mcp.json`, `~/.copilot/mcp-config.json`) uses `mcpServers` and flat `oauthClientId`; Microsoft marks `.vscode/mcp.json` as the older location (verify which your Copilot build reads).

## Sandbox vs production

Copy the Server URL from Setup > MCP Servers in the target org: scratch orgs and some sandboxes get an org-specific URL (e.g. `.../platform/mcp/v1/d/<my-domain>/scratch/platform/sobject-reads`). Activate the server and register the agent inside the target org.

| | Production / Developer Edition | Sandbox / scratch |
|---|---|---|
| MCP URL | `https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads` | `https://api.salesforce.com/platform/mcp/v1/sandbox/platform/sobject-reads` |
| Authorize | `https://login.salesforce.com/services/oauth2/authorize` | `https://test.salesforce.com/services/oauth2/authorize` |
| Token | `https://login.salesforce.com/services/oauth2/token` | `https://test.salesforce.com/services/oauth2/token` |

A My Domain login URL can replace `login.salesforce.com` as the authorization server.

## Security notes

- Every call runs as the authenticating user; object CRUD, FLS, sharing rules and record-level security apply. User name appears in audit trail; API logs show `SALESFORCE_HOSTED_MCP`.
- `sobject-reads` has no write/delete tools. This plugin version uses it exclusively; do not point it at `sobject-all` or Headless 360 for now.
- Tools (per third-party sources, verify against Salesforce reference): `getObjectSchema`, `soqlQuery`, `find` (SOSL), `getUserInfo`, `listRecentSobjectRecords`, `getRelatedRecords`.
- Limits: SOQL max 50,000 records per transaction; `find` returns max 2,000 (third-party; verify). Each call consumes org API quota.
- Restrict sign-in via a permission set on the registered agent.
- Connected Apps are not supported; hand-made External Client Apps only for connections set up before 8 Dec 2026.
- Skills contain no credentials or data.

## Troubleshooting

Claude-specific problems: see the FAQ in [claude-mcp-setup.md](claude-mcp-setup.md).

- Client cannot connect despite successful login: server not activated in Setup > MCP Servers.
- `redirect_uri_mismatch`: callback must match exactly; changes take up to ~30 min.
- Login/consent fails right after registering the agent: wait up to 30 min.
- Login fails with "Missing Consumer Key Parameter" (Setup > Login History): the client sent no client ID.
- Sandbox login fails: using `login.salesforce.com` instead of `test.salesforce.com`, or the prod MCP URL.
- Missing fields/records: FLS or sharing of the signed-in user, not an MCP issue.

## Sources

- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/index.html (403 to fetch; seen via search)
- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/references/reference/sobject-reads.html
- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/activate-mcp-servers.html
- https://developer.salesforce.com/blogs/2026/04/salesforce-hosted-mcp-servers-are-now-generally-available
- https://raw.githubusercontent.com/wiki/forcedotcom/mcp-hosted/FAQ.md
- https://www.speakeasy.com/docs/ai-control-plane/guides/salesforce (endpoint table, ECA settings)
- https://www.librechat.ai/docs/mcp_servers/salesforce
- https://coworker.ai/blog/salesforce-mcp (tools, limits; third-party)
- https://microsoft.github.io/mcscatblog/posts/salesforce-mcp-copilot-studio/
- https://learn.microsoft.com/microsoft-copilot-studio/mcp-add-existing-server-to-agent
- https://troystaylor.com/power%20platform/custom%20connectors/2026-04-28-salesforce-mcp-sobject-connector.html
- https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/extend-copilot-chat-with-mcp
