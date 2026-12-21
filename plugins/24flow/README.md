# 24Flow

Plugin version 0.1.0 · Written for 24Flow 5.27, Scheduling for MTO 3.55, 24Planning 7.6, 24Checklist 4.2 and 24Utils 2.8

Answers questions about production, planning and checklists in [24Flow](https://24flow.eu) — the Salesforce-native MES for make-to-order manufacturers.

One install covers the whole suite. Claude only returns data for apps that exist in your Salesforce org and that your user is allowed to see.

| Area | What you can ask | Docs |
|---|---|---|
| **24Factory** | Production orders, operations, teams, time registrations, POLCA, equipment | [24Flow](https://docs.24flow.eu/) |
| **Schedule4MTO** | Who is available, absences, team capacity load | [24Flow](https://docs.24flow.eu/) |
| **24Planning** | Planner views, data sources, what is planned | [24Planning](https://docs.24planning.eu/?l=en) |
| **24Checklist** | Checklists, checks and results | [24Checklist](https://docs.24checklist.eu/?l=en) |

## What you can ask

- "What's waiting for Welding?"
- "Which orders are late?"
- "Who is clocked in right now?" / "Am I still clocked in?"
- "My hours this week"
- "What is planned for Assembly next week?"
- "Show checklist results for PO-0042"
- "How is team Assembly doing?"
- "What does INBUFFER mean?"

**More detailed**

- "My shift is ending. Make a handover for Welding: who worked today, what is still running, what is waiting, and are there open incidents?"
- "PO-0042 has to leave on Friday. What still has to be done, which teams have to do it, and is any material missing?"

You get a short answer first, then a table with the details.

## What's inside

Skills are jobs. Product notes (objects, fields, statuses) live in `shared/products/` and are loaded by the skill that needs them.

| Skill | Answers |
|---|---|
| **explain** | what a term or product means ("what is POLCA", "what does INBUFFER mean") |
| **production-orders** | open and late orders, operations, team buffer and work in process, how many orders can be released, material, POLCA |
| **timesheets** | hours, who is clocked in, missing registrations, timesheet check against planning |
| **incidents-equipment** | machines with problems, open incidents, recurring problems |
| **reports** | KPIs: utilisation, throughput, lead time, on-time delivery, scrap, OEE |
| **teams-skills** | team members, skills, skill gaps, open trainings |
| **capacity** | who is available, absences, team capacity load |
| **planned-work** | what is planned for a team, person or resource; planner views |
| **checklist-results** | checklist results, completion, out-of-range values |
| **team-status** | the status of a team across all topics, or a shift handover |

The `shared/` folder holds the rules every skill follows: how to use the connection, how to find "me" and a team, the answer format and the read-only rule.

## What it connects to

One connection: Salesforce hosted MCP **SObject Reads** (`https://api.salesforce.com`).

This version is **read-only**. Claude can look up 24Flow data and cannot create, change or delete records. Questions such as "approve the timesheets", "release these orders" or "John called in sick" are answered by showing the relevant data, so you can make the change in 24Flow.

Later versions may support writable Salesforce MCP servers (SObject Mutations, SObject All, or Headless 360). Until those skills exist, keep using SObject Reads.

- **Sends**: your Salesforce sign-in and the queries Claude writes to answer your question
- **Fetches**: the matching records and field descriptions, which Claude uses in your conversation
- **Read-only for now**: cannot create, change or delete records
- **Your own access**: you only see what your Salesforce user is allowed to see
- **Personal data**: answers can contain employee names, hours, absences and skills from your org. They are shown only in your conversation; the plugin stores nothing

The plugin runs no scripts and sends nothing to 24Flow or any other service.

If an app is not installed in your org, or you have no access to it, Claude says so instead of guessing.

## Setup

You need at least one 24Flow app in Salesforce. Setup has two parts:

- **A. In Salesforce:** a Salesforce admin does this once per org.
- **B. In Claude:** add the plugin and the Salesforce connector.

The plugin itself contains no connection details. Every Salesforce org has its own Server URL and Consumer Key, so you add the connector in Claude yourself.

### A. In Salesforce (admin, once per org)

Try it in a sandbox first.

1. **Activate the server.** In Setup, search for **MCP Servers**, open **SObject Reads** and click **Activate**.
   For now, use SObject Reads: it can only read. Do not use Headless 360 or the SObject All, Mutations or Deletes servers with this plugin version.
2. **Copy the Server URL** from the SObject Reads page. It is different for production and for each sandbox, so always copy it from the org you are connecting.
3. **Get access to the Headless Toolkit.** Assign the **Manage Headless Toolkit** permission set to the admin who registers Claude.
4. **Register Claude as an agent.** Open the **Headless Toolkit** app from the App Launcher. On **Register an agent**, click **Start Registration** and fill in:
   - **Name:** for example `Claude 24Flow`, and who manages it.
   - **Where it runs:** on the provider's server for claude.ai and Claude Desktop; on the user's local machine for Claude Code.
   - **Authentication:** **With Salesforce (OAuth)**, with this Redirect URL:
     - claude.ai and Claude Desktop: `https://claude.ai/api/mcp/auth_callback`
     - Claude Code: `http://localhost:53280/callback`
   - **Permission set** (optional): users who have it may connect. Leave it empty to let every user connect.
   - **Scope** (optional): leave it empty, or include the `sfy24__` objects of the 24Flow apps you use. Claude cannot read objects that the scope leaves out.
5. **Copy the Consumer Key.** In the Headless Toolkit app, open **Agent Identity**, select your agent, and under **Authentication** click **View in Setup** next to **Consumer Key & Secret**.
   If the agent requires a Consumer Secret, the connector needs it too. Give the secret only to the person who sets up the connector, not to users.
6. **Send the details.** Send the **Server URL** and the **Consumer Key** to the person who sets up Claude.

**Already connected through an External Client App you created yourself?** Salesforce no longer allows new connections through a manually created External Client App; the MCP scope (`mcp_api`) cannot be added anymore. An existing app keeps working until 8 December 2027. Register an agent as above before then.

### B. In Claude

**claude.ai and Claude Desktop (Team or Enterprise plan)**

1. **Owner:** go to **Organization settings > Plugins & skills** and add the 24Flow plugin.
2. **Owner:** go to **Organization settings > Connectors**, click **Add custom connector** and fill in:
   - **Name:** for example `24Flow Salesforce`
   - **URL:** the Server URL
   - **OAuth client ID:** the Consumer Key
   - **OAuth client secret:** leave empty, unless the agent requires a secret
3. **Each user:** go to **Customize > Connectors**, click **Connect** next to the Salesforce connector, log in with your own Salesforce login and click **Allow**.

On individual plans, each user does these steps themselves. Add the connector under **Customize > Connectors > Add > Custom > Web**.

**Claude Code**

1. Install the 24Flow plugin.
2. Add the connector with your Server URL and Consumer Key:

   ```
   claude mcp add --transport http salesforce <SERVER_URL> --client-id <CONSUMER_KEY> --callback-port 53280
   ```

   If the agent requires a Consumer Secret, add `--client-secret` to the command. Claude Code then asks you for the secret.
3. Run `/mcp`, choose **salesforce** and click **Authenticate**. Log in with your own Salesforce login.

### Check that it works

Start a new chat and ask: "Who am I in Salesforce, and which org am I connected to?" Claude should give your own name and the org you expect.

### Costs

Salesforce counts each request through its MCP servers as an Agent Action and may bill it, for example in Flex Credits. Check with your Salesforce account team. The plugin keeps the number of requests low: it lets Salesforce calculate totals and limits the number of rows it fetches.

## Good to know

- No period given? Time questions use **this week**. The answer states the period.
- For now it cannot release orders, approve timesheets, start/stop time, or change settings. It can show the data for those actions.
- "My hours" / "my team" need the Salesforce user linked to a 24Flow employee.

## Troubleshooting

- **Sign-in works, but Claude cannot connect:** the SObject Reads server is not active, or the Server URL is wrong. Check the server in Setup > MCP Servers and copy its URL again.
- **`redirect_uri_mismatch`:** the Redirect URL in the agent registration does not match. Use the claude.ai URL for claude.ai and Claude Desktop, and the localhost URL for Claude Code.
- **You are not allowed to connect:** the agent registration has a permission set, and your user does not have it. Ask your admin.
- **Sign-in fails right after setup:** a new registration can take up to 30 minutes to work.
- **"You can't add the MCP OAuth scope to this external client app":** you are creating an External Client App yourself. Register an agent in the Headless Toolkit instead (step A4).
- **Claude Code shows "Dynamic Client Registration rejected" or `invalid_client`:** the connector has no Consumer Key. Add it with `--client-id`, as in step B.
- **Missing records or fields:** check the user's permission sets and sharing, and check that the agent's scope includes the `sfy24__` objects.
- **App not available:** the matching 24Flow package may not be installed in the org.

## Help

[support@24flow.eu](mailto:support@24flow.eu) · [Privacy policy](https://24flow.eu/privacy-policy/)
