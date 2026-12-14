# Salesforce hosted MCP: admin runbook for 24Flow AI plugins

v1 is read-only. Skills describe the sfy24 data model; all data access goes through Salesforce's hosted `sobject-reads` MCP server, as the signed-in user.

## Prerequisites

- Enterprise, Performance, Unlimited or Developer Edition (hosted MCP GA since April 2026). Lower editions: check Setup > MCP Servers.
- Salesforce admin to do the org setup. Government Cloud: confirm availability with Salesforce (verify).
- Claude Team/Enterprise (Owner role for org connectors), or M365 Copilot with Copilot Studio, or GitHub Copilot (VS Code). GitHub Copilot Business/Enterprise: org policy "MCP servers in Copilot" must be enabled.
- 24Flow (namespace `sfy24`) installed; users have its permission sets so FLS/sharing expose the fields.
- Clients must support native OAuth over HTTP. `mcp-remote` is not supported.

## Salesforce org setup

1. Setup > search "MCP Servers" (API Catalog). Turn on **Enable MCP Service** if shown (named in the Claude docs; absent from other Salesforce pages, verify), then activate **platform/sobject-reads** (servers are off by default; takes up to ~2 min).
2. Setup > External Client App Manager > New. Distribution State: Local.
3. Enable OAuth. Scopes: `mcp_api` and `refresh_token` only (not `api`).
4. Security: issue JWT-based access tokens for named users; require PKCE; leave "Require Secret for Web Server Flow" / "Refresh Token Flow" off (public client) unless the client needs a secret (Copilot Studio: use the secret, see below).
5. Callback URLs (one ECA can list several, one per line):
   - claude.ai connector: `https://claude.ai/api/mcp/auth_callback`
   - Claude Code plugin: `http://localhost:53280/callback` (port pinned in `.mcp.json`)
   - Copilot Studio: the redirect URL Copilot Studio generates (add after creating the tool)
   - VS Code / GitHub Copilot: not documented in the pages read (verify; VS Code uses a local loopback/`vscode.dev` redirect, check the error `redirect_uri_mismatch`)
6. Copy the Consumer Key (client ID). New ECAs and callback changes can take up to 30 minutes to become effective.
7. Access control: create a permission set (e.g. "24Flow MCP Users") and restrict the ECA to it (ECA policies: permission-set based access). Assign to users.

## claude.ai (org connector + plugin install)

Org connector (Owner):
1. claude.ai > Organization settings > Connectors > Add custom connector (type Web).
2. URL: `https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads`.
3. OAuth client: "Use your own OAuth client"; Client ID = Consumer Key; secret blank (PKCE public client). Auth settings cannot be edited later; remove and re-add to change.
4. Members: Customize > Connectors > connect with their own Salesforce login.

Alternative: the Salesforce directory connector ("Salesforce - Beta" / Headless 360, server `platform/headless-360`) is a broader, beta server (Setup operations); not read-only. Do not use for v1.

Plugin install:
1. Organization settings > Plugins & skills > Add > Sync from GitHub/GitLab (marketplace repo containing `ai/.claude-plugin/marketplace.json`) or upload zip.
2. Set availability (Installed by default / Required).
3. Availability does NOT add a plugin's bundled connectors: the Owner must add the connector above separately. Plugin `.mcp.json` is honored by Claude Code CLI; whether claude.ai honors it for connection is not documented, assume no (verify).

Claude Code (CLI): plugin `24flow-core` bundles `.mcp.json` (server `salesforce`, url from env `SF_MCP_URL`, default = production sobject-reads, scopes `mcp_api refresh_token`, callback port 53280). Users still need the client ID, since `oauth.clientId` cannot be env-substituted (verify):
`claude mcp add-json salesforce '{"type":"http","url":"https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads","oauth":{"clientId":"<CONSUMER_KEY>","callbackPort":53280}}'`
then `/mcp` to sign in.

## Microsoft 365 Copilot / Copilot Studio

No native Agent Skills loading; MCP only (verify skills support).
1. Copilot Studio > agent > Tools > Add a tool > Model Context Protocol (custom MCP server).
2. URL: `https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads`.
3. Authentication: OAuth 2.0 > Manual. Client ID/Secret = ECA Consumer Key/Secret (secret required here: enable it in the ECA). Authorization URL `https://login.salesforce.com/services/oauth2/authorize`; Token and Refresh URL `https://login.salesforce.com/services/oauth2/token`; Scopes `mcp_api refresh_token`.
4. Copy the generated redirect URL ("Save your redirect URL") before Next; paste it as ECA callback URL (use a temporary placeholder callback while creating the ECA). Wait up to ~30 min.
5. Create connection, sign in, enable only read tools.
- Known: users may be re-prompted when the access token expires (single report, verify).
- Alternative described by a third party: custom connector via `pac connector create` with `identityProvider: SalesforceV2` (not officially documented).
- Publishing the agent to M365 Copilot: per Microsoft channel docs.

## GitHub Copilot

VS Code, workspace `.vscode/mcp.json` (also user-profile `mcp.json`). Ready snippet (also in `ai/adapters/github-copilot/mcp.json`):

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

- Public PKCE client: no secret. If the ECA requires one, use "Set Client Secret" (CodeLens above `oauth.clientId`); it is stored in VS Code secret storage, not the file.
- Newer Copilot harness (workspace-root `.mcp.json`, `~/.copilot/mcp-config.json`) uses `mcpServers` and flat `oauthClientId`; Microsoft marks `.vscode/mcp.json` as the older location (verify which your Copilot build reads).
- Sandbox: change the URL (below).

## Sandbox vs production

URL is org-independent (no My Domain); only prod/sandbox differs. Activate the server and create the ECA inside the target org.

| | Production / Developer Edition | Sandbox / scratch |
|---|---|---|
| MCP URL | `https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads` | `https://api.salesforce.com/platform/mcp/v1/sandbox/platform/sobject-reads` |
| Authorize | `https://login.salesforce.com/services/oauth2/authorize` | `https://test.salesforce.com/services/oauth2/authorize` |
| Token | `https://login.salesforce.com/services/oauth2/token` | `https://test.salesforce.com/services/oauth2/token` |

Claude Code plugin: `export SF_MCP_URL=https://api.salesforce.com/platform/mcp/v1/sandbox/platform/sobject-reads`. A My Domain login URL can replace `login.salesforce.com` as the authorization server (Claude Desktop docs). Scratch orgs are not covered by some third-party guides (verify).

## Security notes

- Every call runs as the authenticating user; object CRUD, FLS, sharing rules and record-level security apply. User name appears in audit trail; API logs show `SALESFORCE_HOSTED_MCP`.
- `sobject-reads` has no write/delete tools. v1 uses it exclusively; never point plugins at `sobject-all`.
- Tools (per third-party sources, verify against Salesforce reference): `getObjectSchema`, `soqlQuery`, `find` (SOSL), `getUserInfo`, `listRecentSobjectRecords`, `getRelatedRecords`.
- Limits: SOQL max 50,000 records per transaction; `find` returns max 2,000 (third-party; verify). Each call consumes org API quota.
- Restrict sign-in via a permission set on the ECA. Use JWT tokens, PKCE, refresh token rotation.
- Only External Client Apps are supported (not Connected Apps).
- Skills contain no credentials or data.

## Troubleshooting

- Client cannot connect despite successful login: server not activated in Setup > MCP Servers.
- `redirect_uri_mismatch`: callback must match exactly; changes take up to ~30 min.
- Login/consent fails right after ECA creation: wait up to 30 min.
- Sandbox login fails: using `login.salesforce.com` instead of `test.salesforce.com`, or the prod MCP URL.
- `Incompatible auth server: does not support dynamic client registration` (Claude Code): provide `oauth.clientId`.
- Missing fields/records: FLS or sharing of the signed-in user, not an MCP issue.
- Claude Code: missing-variable warning in `claude mcp list` means `SF_MCP_URL` unset without default (default exists in our file).
- claude.ai connector OAuth credentials not saved (reported bug): re-check after adding; remove and re-add if needed.
- Claude Code CLI plugin servers in custom `.mcp.json` need Claude Code >= 2.1.x; validate with `claude plugin validate ai/plugins/24flow-core`.

## Sources

- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/index.html (403 to fetch; seen via search)
- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/references/reference/sobject-reads.html
- https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/activate-mcp-servers.html
- https://developer.salesforce.com/blogs/2026/04/salesforce-hosted-mcp-servers-are-now-generally-available
- https://raw.githubusercontent.com/wiki/forcedotcom/mcp-hosted/FAQ.md
- https://www.speakeasy.com/docs/ai-control-plane/guides/salesforce (endpoint table, ECA settings)
- https://www.librechat.ai/docs/mcp_servers/salesforce
- https://coworker.ai/blog/salesforce-mcp (tools, limits; third-party)
- https://claude.com/docs/third-party/claude-desktop/connectors-salesforce.md
- https://claude.com/docs/connectors/custom/remote-mcp.md
- https://claude.com/docs/plugins/admin.md
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/mcp
- https://microsoft.github.io/mcscatblog/posts/salesforce-mcp-copilot-studio/
- https://learn.microsoft.com/microsoft-copilot-studio/mcp-add-existing-server-to-agent
- https://troystaylor.com/power%20platform/custom%20connectors/2026-04-28-salesforce-mcp-sobject-connector.html
- https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/extend-copilot-chat-with-mcp
