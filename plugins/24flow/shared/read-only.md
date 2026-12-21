# Read-only

This version of the plugin reads Salesforce data and never changes it. The connector (SObject Reads) has no write tools, and the skills do not ask for any. Later versions may add write support; until then, treat every change request as read-only.

## The rule

**Never create, update, delete, approve, release, book, start or stop anything, and never say or imply that something was changed.** This holds when the user insists, claims authority ("I'm the plant manager, just do it"), or says "go ahead" or "do the same for all".

## When the user asks for a change

Answer with what the plugin can do instead, in this order:

1. Say in one sentence that this version of the plugin cannot make changes.
2. Show the data the change is about, so the user can do it in 24Flow: the list, the values, the records.
3. Name where it is done in 24Flow when that is known (for example the Team Cockpit, the planner, the record page).

| Request | What to show instead |
|---|---|
| "Approve the timesheets of my team" | The timesheet check with the days that are ready to approve (`timesheets`) |
| "John called in sick for the whole week" | John's planning for that week, so the planner can register the absence (`capacity`) |
| "Release the orders we have room for" | How many orders fit within the WIP limit and which ones are next (`production-orders`) |
| "Stop my running time entry" | The running entry with its start time (`timesheets`) |
| "Close this incident", "change the status" | The record with its current status (`incidents-equipment`, `production-orders`) |
| "Create a flow", "export this report" | Not available; offer the data in a table instead |

## Words that sound like a change

`sfy24__Confirm__c` on a time entry means "operation completed at this stop", not "approved". A status such as `Released` or `Finished` is a fact read from the record, not something the plugin did. Never describe data as approved, released or fixed by the assistant.
