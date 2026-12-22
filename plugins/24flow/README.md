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
| **reports** | KPIs per team, order or machine: utilisation, throughput, lead time, on-time delivery, scrap, OEE |
| **teams-skills** | team members, skills, skill gaps, open trainings |
| **capacity** | who is available, absences, team capacity load |
| **planned-work** | what is planned for a team, person or resource; planner views |
| **checklist-results** | checklist results, completion, out-of-range values |
| **team-status** | the status of a team across all topics, or a shift handover |

The `shared/` folder holds the rules every skill follows: how to use the connection, how to find "me" and a team, the answer format and the read-only rule.

## What it connects to

One connection: your own Salesforce org, through the read-only Salesforce connector **SObject Reads**. Your organization runs and manages this connector; the plugin contains no connector and no connection details.

The plugin uses these tools of the connector. All of them only read.

| Tool | What Claude uses it for |
|---|---|
| `soqlQuery` | Run a query (SOQL) for every data question: lists, totals, filters |
| `getObjectSchema` | Check object and field names, types and picklist values before querying |
| `find` | Search records by text (SOSL), for example a person, team or order when the exact name is unknown |
| `getUserInfo` | Find out who the signed-in user is, to answer questions about "me" |
| `getRelatedRecords` | Fetch the child records of a known record |
| `listRecentSobjectRecords` | List recently viewed records (rarely used) |

This version is **read-only**. Claude can look up 24Flow data and cannot create, change or delete records. Questions such as "approve the timesheets", "release these orders" or "John called in sick" are answered by showing the relevant data, so you can make the change in 24Flow.

This version works with SObject Reads only. Later versions may also support Salesforce connectors that can change data.

- **Sends**: your Salesforce sign-in token and the queries Claude writes to answer your question
- **Fetches**: the matching records and field descriptions, which Claude uses in your conversation
- **Read-only for now**: cannot create, change or delete records
- **Your own access**: you only see what your Salesforce user is allowed to see
- **Personal data**: answers can contain employee names, hours, absences and skills from your org. They are shown only in your conversation; the plugin stores nothing
- **Absences without a reason**: Claude reads only the dates of an absence, never whether it is sickness, vacation or something else

The plugin runs no scripts and sends nothing to 24Flow or any other service. All data goes between Claude and your Salesforce org only. See [PRIVACY.md](PRIVACY.md) for the full privacy policy.

If an app is not installed in your org, or you have no access to it, Claude says so instead of guessing.

## Before you start

- At least one 24Flow app is installed in your Salesforce org.
- Your organization runs the read-only Salesforce connector SObject Reads and has made it available to you in Claude. Your Salesforce administrator decides who may use it and has the address.
- You are signed in to that connector with your own Salesforce login.

### Check that it works

Start a new chat and ask: "Who am I in Salesforce, and which org am I connected to?" Claude should give your own name and the org you expect.

### Costs

Salesforce counts each request through its MCP servers as an Agent Action and may bill it, for example in Flex Credits. Check with your Salesforce account team. The plugin keeps the number of requests low: it lets Salesforce calculate totals and limits the number of rows it fetches.

## Good to know

- No period given? Time questions use **this week**. The answer states the period.
- For now it cannot release orders, approve timesheets, start/stop time, or change settings. It can show the data for those actions.
- "My hours" / "my team" need the Salesforce user linked to a 24Flow employee.
- No scores or rankings of people: Claude does not rate, rank or compare named colleagues (for example "who is the most productive"). It gives figures per team, order or machine, raw hours per person sorted by name, and your own figures.

## Troubleshooting

- **Claude says the Salesforce connector is not connected:** sign in to the Salesforce connector again with your own Salesforce login. If you have no Salesforce connector in Claude, ask your Salesforce administrator.
- **You are not allowed to sign in:** your Salesforce user has no access to the connector. Ask your Salesforce administrator.
- **Every question fails, or Claude has no Salesforce tools:** the connector may be switched off or set up for another org. Ask your Salesforce administrator.
- **Claude names a different org than expected:** the connector points to another org, for example production instead of a sandbox. Ask your Salesforce administrator.
- **Missing records or fields:** Claude sees only what your Salesforce user may see. Check your permission sets and sharing with your administrator.
- **App not available:** the matching 24Flow package may not be installed in the org.

## Help

[support@24flow.eu](mailto:support@24flow.eu) · [Privacy policy for this plugin](PRIVACY.md) · [24Flow privacy policy](https://24flow.eu/privacy-policy/)
