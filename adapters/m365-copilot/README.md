# Microsoft 365 Copilot / Copilot Studio adapter

No file-based config: the Salesforce MCP server is registered in the Copilot Studio UI (manual OAuth 2.0).
Steps and values: `ai/docs/salesforce-mcp-setup.md`, section "Microsoft 365 Copilot / Copilot Studio".

Values (production; sandbox in the runbook):

| Field | Value |
|---|---|
| Server URL | `https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads` |
| Authorization URL | `https://login.salesforce.com/services/oauth2/authorize` |
| Token / refresh URL | `https://login.salesforce.com/services/oauth2/token` |
| Scopes | `mcp_api refresh_token` |
| Client ID / secret | Consumer Key / Secret of the customer's External Client App |
| Callback (in the ECA) | The redirect URL Copilot Studio generates ("Save your redirect URL") |

Skills (Agent Skills format) are not loaded by Copilot Studio automatically; paste the skill text into the agent instructions (verify current support).
