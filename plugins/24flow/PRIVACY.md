# Privacy: 24Flow plugin for Claude

This policy covers the 24Flow plugin for Claude. It explains which data the plugin handles and where that data goes. The general privacy policy of 24Flow bv, for our website and services, is at https://24flow.eu/privacy-policy/.

## What the plugin is

The plugin is a set of instructions (skills) that teach Claude how 24Flow stores its data in Salesforce. It contains no program code, no data and no connection details. It runs no scripts and has no server of its own.

## Where your data goes

- **Between Claude and your own Salesforce org only.** Claude reads your 24Flow data through the Salesforce hosted MCP server SObject Reads. You or your administrator set up this connection yourselves, with a registration in your own Salesforce org.
- **Nothing goes to 24Flow.** 24Flow bv receives, stores and processes no data from your org or from your conversations through this plugin.
- **No other services.** The plugin sends nothing to any other service.

## What Claude reads

- **Your own access only.** Claude signs in as you, with your own Salesforce login. It sees only what your Salesforce user may see: object permissions, field-level security and sharing all apply.
- **Read-only.** The connection can search and read records. It cannot create, change or delete them.
- **Personal data.** Answers can contain names of employees, registered hours, planning, skills, trainings and checklist results from your org, depending on the question.
- **No scores or rankings of people.** The plugin tells Claude never to rate, rank or compare named employees, for example on productivity or utilisation. Figures like these are given per team, order or machine, or to users about themselves.
- **Absences without a reason.** The plugin tells Claude to ask Salesforce only for the dates of an absence, never its type (such as sickness or vacation), and not to show the type, even when asked.

## Who is responsible

- **Your Salesforce org:** your organization decides who may connect and what each user can see. Salesforce's terms and privacy policy apply to the connection and to how Salesforce logs and bills requests.
- **Your conversations:** Anthropic processes your conversations with Claude, including the data Claude reads, under your agreement with Anthropic and Anthropic's privacy policy. How long conversations are kept depends on your Claude plan and settings.
- **The plugin:** the plugin stores nothing itself.

## Taking access away

Remove the Salesforce connector in Claude, or ask your Salesforce administrator to remove your access. The plugin keeps nothing that needs to be deleted.

## Contact

Questions about this policy: support@24flow.eu, or https://24flow.eu/contact/.
