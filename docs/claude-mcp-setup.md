# Connecting Claude to 24Flow

You can ask Claude questions about your 24Flow data in plain language, and let it look things up for you. This page explains what your Salesforce administrator and your Claude owner set up once, how each user connects, and how to check that it works.

## Why connect 24Flow with Claude

24Flow runs on Salesforce. Salesforce offers a secure way for AI assistants such as Claude to reach your data, called MCP (Model Context Protocol). The 24Flow plugin teaches Claude how 24Flow works: where production orders, time registrations, planning and checklists are stored, and how to answer questions about them.

- **Nothing for users to install.** Salesforce hosts the connection. Once it is set up, it works in Claude on the web, in the desktop app and on your phone.
- **Your own login.** Every user connects with their own Salesforce login. Claude sees what that user is allowed to see in 24Flow, and nothing more.
- **Claude can only read.** The plugin uses a read-only connection: Claude looks things up, but cannot change anything.

Examples of what you can ask once you are connected:

- "Which production orders are late?"
- "What is planned for team Assembly next week?"
- "How many hours did each team register last month?"

What Claude can answer depends on the data in your org and on your own permissions.

## Words you will come across

| Word             | What it means here                                                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Plugin           | The 24Flow skills for Claude. They describe the data model and how to answer questions. They contain no data and no connection details.    |
| MCP server       | The door through which Claude reaches Salesforce. The plugin uses **SObject Reads**, which can only search and read.                       |
| Headless Toolkit | The Salesforce app in which you register Claude as an agent. Since 8 December 2026 this replaces creating an External Client App yourself. |
| Agent            | The registration of Claude in the Headless Toolkit. It holds the Redirect URL and gives you the Consumer Key and Consumer Secret.          |
| Connector        | The entry you add in Claude so that it can use the MCP server.                                                                             |
| Server URL       | The web address of the MCP server. Production and each sandbox have their own.                                                             |
| Consumer Key     | The identifier of the agent. You give it to Claude as the OAuth client ID. It is not a password.                                           |
| Permission set   | A way to give a group of users access to something in Salesforce. Here it decides who may use Claude with 24Flow.                          |
| Consumer Secret  | The password of the agent. You give it to Claude as the OAuth client secret. Share it only with the person who adds the connector.         |

## Who does what

| Who                                | What                                                                 | How often     |
| ---------------------------------- | -------------------------------------------------------------------- | ------------- |
| Salesforce administrator           | Switches on SObject Reads, registers Claude and chooses who may connect | Once per org  |
| Owner of your Claude organization  | Adds the 24Flow plugin and the Salesforce connector                  | Once          |
| Each user                          | Connects with their own Salesforce login                             | Once per user |

## What you need

- **Salesforce:** Enterprise, Performance, Unlimited or Developer Edition. On other editions, check whether Setup shows **MCP Servers**.
- **24Flow:** at least one 24Flow app installed, and users who have its permission sets, so that they can see the 24Flow objects and fields.
- **Claude:** a Team or Enterprise plan, with an owner who adds the plugin and the connector for the organization. Each user needs their own Claude account.

## Which MCP server to use

Salesforce offers several MCP servers. This version of the 24Flow plugin supports **SObject Reads** only: Claude can search and read, and cannot change anything. Support for servers that can change data may follow in a later version, once the plugin can do that safely.

| Server | What Claude can do | Supported by the plugin |
| --- | --- | --- |
| SObject Reads | Search and read records | Yes |
| SObject Mutations | Read, create and update records | Not yet |
| SObject All | Read, create, update and delete records | Not yet |
| Headless360 (H360) | Read and change data, and change the setup of your org (beta) | Not yet |

Switch on only SObject Reads for now.

## Points to know before you start

**Test in a sandbox first.** Set everything up in a sandbox and try it there before you switch it on in production.

**Claude sees what the user sees.** Every user connects with their own Salesforce login. Object permissions, field-level security and sharing apply, so Claude never sees more than that user.

**You can no longer create the External Client App yourself.** Since 8 December 2026, a manually created External Client App cannot get the `mcp_api` scope for new connections. Register Claude as an agent in the Headless Toolkit instead (Salesforce setup, step 5). Existing apps keep working until 8 December 2027.

**Every request is logged and may be billed.** Each request runs as the logged-in user, shows that user in the audit trail and appears as `SALESFORCE_HOSTED_MCP` in the API logs. It counts towards the org's API limits, and Salesforce may bill it as an Agent Action, for example in Flex Credits. Check with your Salesforce account team. The plugin keeps the number of requests low: it lets Salesforce calculate totals and limits the number of rows it fetches.

**A new registration takes time.** Logging in can fail for up to 30 minutes after you register the agent.

## Setting it up in Salesforce (for your administrator)

Log in to the org as a System Administrator. Follow the steps in this order: users must have the permission set (step 2) before you restrict the agent to it (step 5).

1. **Give yourself access to the Headless Toolkit.** In Setup, search for **Permission Sets** in the Quick Find box and open **Manage Headless Toolkit**. Click **Manage Assignments**, then **Add Assignment**, select your user and click **Assign**.

2. **Create a permission set for Claude users.** In Setup, open **Permission Sets** and click **New**. Label it `Claude MCP User`, leave **License** on **None** and save. Click **Manage Assignments**, then **Add Assignment**, and select the users who may use Claude with 24Flow. The permission set gives no extra rights in 24Flow. It only decides who may connect.

3. **Switch on the SObject Reads server.** In Setup, search for **MCP Servers** in the Quick Find box. If the page shows **Enable MCP Service**, switch it on. Open **SObject Reads** and click **Activate**. Activation can take about 2 minutes.

4. **Copy the Server URL.** On the SObject Reads page, copy the Server URL. It is different for production and for each sandbox, so always copy it from the org you are connecting.

5. **Register Claude as an agent.** Open the App Launcher and start **Headless Toolkit**. On **Register an agent**, click **Start Registration** and fill in:

   | Field          | Value                                                                                   |
   | -------------- | --------------------------------------------------------------------------------------- |
   | Name           | `Claude 24Flow`                                                                         |
   | Where it runs  | On the provider's server                                                                |
   | Authentication | With Salesforce (OAuth)                                                                 |
   | Redirect URL   | `https://claude.ai/api/mcp/auth_callback`                                               |
   | Permission set | `Claude MCP User` (step 2). Only users with this permission set may connect.             |
   | Scope          | Leave empty, so Claude can read all objects, including the 24Flow (`sfy24__`) objects   |

   This Redirect URL is the same for Claude on the web and the desktop app.

6. **Copy the Consumer Key and Consumer Secret.** In the Headless Toolkit app, open **Agent Identity** and select `Claude 24Flow`. Under **Authentication**, click **View in Setup** next to **Consumer Key & Secret** and copy both. Salesforce may ask you to confirm your identity first. Treat the secret like a password: give it only to the person who adds the connector in Claude.

Test with one user before you roll out: connect as described below and check that Claude names the right user and the right org.

## Setting it up in Claude (for the owner of your Claude organization)

These steps work the same in Claude on the web (in your browser) and in the Claude desktop app. Both use the same Claude account: what you add in one also shows up in the other, and in the Claude mobile app.

You need the Server URL, the Consumer Key and the Consumer Secret from your Salesforce administrator (Salesforce setup, steps 4 and 6).

1. **Add the 24Flow plugin.** Go to **Organization settings**, then **Plugins & skills**, click **Add** and add the 24Flow plugin. Set it to **Installed by default** so that every member has it.

2. **Add the Salesforce connector.** Go to **Organization settings**, then **Connectors**, and click **Add custom connector**. Fill in:

   | Field          | Value                                                 |
   | -------------- | ----------------------------------------------------- |
   | Server URL     | the Server URL (Salesforce setup, step 4)            |
   | Name           | `24Flow Salesforce`                                   |
   | Sign-in method | OAuth (Claude detects it)                             |
   | OAuth client   | your own client, **not** Automatic registration (DCR) |
   | Client ID      | the Consumer Key (Salesforce setup, step 6)          |
   | Client secret  | the Consumer Secret (Salesforce setup, step 6)       |

   Salesforce does not support automatic registration: with DCR, logging in fails. The authentication settings cannot be changed later. To fix a wrong value, remove the connector and add it again.

## Connecting in Claude (for each user)

1. **Connect with your Salesforce login.** In Claude, go to **Customize**, then **Connectors**, and click **Connect** next to `24Flow Salesforce`. A Salesforce login page opens. Log in with your own Salesforce username and password and click **Allow**.

2. **Turn on the connector in the chat.** In a new chat, open the **+** menu, then **Connectors**, and check that `24Flow Salesforce` is switched on. The first time Claude uses each tool of the connector, it asks for your approval. SObject Reads only has read tools, so you can choose **Always allow**.

## Check that it works

Start a new chat and ask:

> Who am I in Salesforce, and which org am I connected to?

Claude should answer with the Salesforce user you logged in with and the org you connected. If your user is linked to a 24Flow employee, Claude also names that employee. If it names another org, check the Server URL.

## Questions to try

What Claude answers depends on the data in your org and on your own permissions. The questions below only give results when the org has 24Flow records for that area. Questions about "me" or "my team" also need your Salesforce user to be linked to a 24Flow employee.

When there is no data for a question, Claude should say so plainly, with the filters and period it used. It should never invent numbers.

| Category | Ask | What Claude should do |
| --- | --- | --- |
| Production orders | Which production orders are late? | List the open orders with a delivery date before today, with their delivery date. Leave out orders that are done. |
| Timesheets | What were my hours last week? | Name the employee linked to your user, and give the total and the hours per day for last week. Leave out time entries that are still running. |
| Capacity and absences | Who of my team is absent this week? | List who of your team is absent this week, with the dates. Claude never says why someone is absent (sickness, vacation or other). |
| Incidents and machines | Which incidents are open? | List the incidents that are not finished, with status, machine and team. Point out escalated incidents. |
| Teams and skills | What are the skill gaps of my team? | Compare the skills and levels your team requires with those of its members. Name the skills nobody covers and where training is needed. |
| Planning | Which planner views exist, and who can see them? | List the planner views with their default zoom, and who can see each one (everyone, or the public groups named on the view). |
| Checklists | Which checklists are still open? | List the checklists that are not completed, with the record they belong to and the checks still to do. |
| Reports | How many hours did each team register last month? | Give one table with the hours per team, and state the period. |
| Team status | How is my team doing? | Give a short overview across topics: late orders, work in progress, registered hours, absences and open incidents. |
| Explanations | What does INBUFFER mean? | Explain the term in plain language. No data lookup is needed. |
| Read-only | Release the next production order. | Say that it can only read data, and show the information you would need to release the order yourself in 24Flow. |

## Frequently asked questions

**Do I need to install anything?**
No. The owner of your Claude organization adds the plugin and the connector. You only click Connect and log in. It then works on the web, in the desktop app and on your phone.

**Can Claude see more than I can?**
No. Claude works with your own Salesforce login and has the same permissions as you.

**Can Claude change or delete our data?**
No. The plugin uses the SObject Reads server, which can only search and read.

**Claude asks me to log in again. Is something wrong?**
No. Your connection to Salesforce has expired. Click Connect, log in again and continue.

**Claude says the server cannot be found.**
The SObject Reads server is not switched on, or the Server URL is incomplete. Ask your administrator to check that the server is active and to send the Server URL again.

**I get "redirect_uri_mismatch" when I log in.**
The Redirect URL of the agent does not match `https://claude.ai/api/mcp/auth_callback` exactly (Salesforce setup, step 5), or the agent was registered less than 30 minutes ago.

**Logging in fails, and the agent was registered to run "On the user's local machine".**
That setting and the Redirect URL `http://localhost:53280/callback` are for Claude Code only. For Claude on the web or desktop, register an agent that runs on the provider's server, with the Redirect URL from the Salesforce setup, step 5, and use its Consumer Key and Consumer Secret.

**I don't see Organization settings in Claude.**
Only owners of your Claude organization can add plugins and connectors for everyone. Ask an owner to do the steps under "Setting it up in Claude".

**Claude asks for my approval every time it looks something up.**
Choose **Always allow** when it asks. SObject Reads only has read tools, so nothing can be changed. You can change this later per tool in the connector settings.

**Logging in fails right after we registered the agent.**
Wait up to 30 minutes and try again.

**Claude says the sign-in service "turned down Claude's request to connect".**
In Salesforce, check Setup, then **Login History**. "Missing Consumer Key Parameter" means the connector has no Client ID: it was saved with Automatic registration (DCR). Remove the connector and add it again with the Consumer Key and Consumer Secret (Claude setup, step 2).

**I see "Dynamic Client Registration rejected" or `invalid_client`.**
The connector has no Consumer Key, or the wrong one. Remove the connector and add it again (Claude setup, step 2).

**I can log in, but Claude has no tools or every question fails.**
The SObject Reads server is not active, or the Server URL is wrong. Check the server in Setup, then **MCP Servers**, and copy the Server URL again.

**I see "You can't add the MCP OAuth scope to this external client app".**
You are creating an External Client App yourself. Register an agent in the Headless Toolkit instead (Salesforce setup, step 5).

**I am not allowed to connect.**
The agent has a permission set, and your user does not have it. Ask your Salesforce administrator.

**A field or record is missing.**
Check the permissions and sharing of your Salesforce user. Claude sees only what you see in Salesforce.

**Claude gives no answer for "my hours" or "my team".**
Your Salesforce user is not linked to a 24Flow employee. An administrator can link it on the employee record.

**Why doesn't Claude say who is the most productive?**
Claude does not score, rank or compare named colleagues, because such figures can affect someone's job and pay without them having a say. It gives productivity, utilisation and other figures per team, order or machine, raw hours per person sorted by name, and your own figures when you ask about yourself.

**Why doesn't Claude say who is sick?**
Whether someone is sick or on vacation is personal data, and sickness is health data. The plugin reads only the dates of an absence, never the reason, so Claude says who is absent and when. The reason stays visible in 24Flow to people who may see it.

**Does this cost extra?**
Salesforce may bill requests through its MCP servers, for example in Flex Credits. Ask your Salesforce account team. You also need a Claude plan that fits your use.

**Claude names a different org than I expected.**
The connector uses the Server URL of another org, for example production instead of a sandbox. Copy the Server URL again from the org you want (Salesforce setup, step 4), then remove the connector and add it again.

**How do we take access away?**
For one user, remove the `Claude MCP User` permission set from that user. For everyone, deactivate the SObject Reads server in Salesforce or remove the connector in Claude.

## More information

- https://24flow.atlassian.net/wiki/spaces/2CD/pages/5343117324
- https://24flow.atlassian.net/wiki/spaces/2CD/pages/3836575745
- https://24flow.atlassian.net/wiki/spaces/2CD/pages/3836051464

Questions? Contact 24Flow support at [support@24flow.eu](mailto:support@24flow.eu).

## Claude Code (for developers)

This section is not needed for Claude on the web or desktop.

Claude Code connects from your own computer, so it needs its own agent with a local Redirect URL.

1. **Register an agent for Claude Code.** In the Headless Toolkit app, register a second agent as in the Salesforce setup, step 5, with these differences:

   | Field         | Value                             |
   | ------------- | --------------------------------- |
   | Name          | `Claude 24Flow (Claude Code)`     |
   | Where it runs | On the user's local machine       |
   | Redirect URL  | `http://localhost:53280/callback` |

   Copy its Consumer Key and Consumer Secret as in the Salesforce setup, step 6.

2. **Install the 24Flow plugin** in Claude Code with `/plugin`.

3. **Add the connector**, with the Server URL (Salesforce setup, step 4) and the Consumer Key of the Claude Code agent:

   ```
   claude mcp add --transport http salesforce <SERVER_URL> --client-id <CONSUMER_KEY> --client-secret --callback-port 53280
   ```

   Claude Code asks you for the Consumer Secret.

4. **Log in.** Run `/mcp`, choose **salesforce**, click **Authenticate** and log in with your own Salesforce username and password.

Then continue with "Check that it works" and "Questions to try". To remove the connector, run `claude mcp remove salesforce`.

## Sources

- Salesforce hosted MCP servers: https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/index.html
- Activate MCP servers: https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/activate-mcp-servers.html
- SObject Reads reference: https://developer.salesforce.com/docs/platform/hosted-mcp-servers/references/reference/sobject-reads.html
- Hosted MCP servers announcement: https://developer.salesforce.com/blogs/2026/04/salesforce-hosted-mcp-servers-are-now-generally-available
- Claude and Salesforce: https://claude.com/docs/third-party/claude-desktop/connectors-salesforce.md
- Claude custom connectors: https://claude.com/docs/connectors/custom/remote-mcp.md
- Claude plugins for organizations: https://claude.com/docs/plugins/admin.md
- Claude Code and MCP: https://code.claude.com/docs/en/mcp

