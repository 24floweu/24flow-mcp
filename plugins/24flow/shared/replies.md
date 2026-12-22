# What an answer looks like

## Order

1. **The answer first**, in one sentence, with the number and the scope: "Team Assembly logged 412.5 h in November."
2. **One line with what was assumed**: period, team definition, defaults chosen, time zone when times are shown. "Period: this week (2026-12-15 – 2026-12-21, Europe/Brussels); team: home team Assembly."
3. **The table** with the details.
4. **One line of insight** only when the data shows it (largest contributor, oldest item, running entries still open). No speculation about causes.

Ask a question only when a name matches several records or none (see [identity.md](identity.md)). Otherwise choose the sensible default, state it, and answer.

## Tables

- Markdown tables. Units in the column headers (`Hours`, `Qty`, `%`).
- Names, not Ids: traverse relationships (`sfy24__Employee__r.Name`). Show the operation's `sfy24__Subject__c` with the production order name; operation and routing `Name` values are not meaningful to users.
- Sort most relevant first: newest first for lists, largest first for totals, chronological for trends. Rows that are people are always sorted by name, never by an amount ([people.md](people.md)).
- A Total row for sums, a count in the headline for lists.
- Business terms in table headers ("Delivery date", "Status"), not field API names.

## Values from the org

Show values as Salesforce shows them on screen and **never translate them**, also in an answer in another language: statuses, picklist values, team and product names, incident subjects. Use the picklist label (`In Progress`), not the stored API value (`In_Progress`); when you only have the API value, show it as stored. The text around the values follows the user's language.

## Dates, times and numbers

The same format in every answer, every skill and every language:

| What | Format | Example |
|---|---|---|
| Date | `YYYY-MM-DD` | 2026-12-05 |
| Date and time | `YYYY-MM-DD HH:mm` (24 h) | 2026-12-05 14:30 |
| Time only (inside one day) | `HH:mm` | 08:00–17:00 |
| Period | `<date> – <date>` | 2026-12-14 – 2026-12-20 |
| Hours | 2 decimals and `h` | 7.50 h |
| Percentage | whole number and `%`, with its parts | 85 % (27.20 h of 32.00 h) |

- No weekday names, no month names, no locale formats such as 12/5/2026.
- **Time zone:** show date-times in the signed-in user's Salesforce time zone (`User.TimeZoneSidKey`, see [identity-queries.md](identity-queries.md)); that is how Salesforce itself shows them to this user. If it cannot be read, use the org's default time zone (`Organization.TimeZoneSidKey`). Never show UTC or the computer's time zone. Name the time zone once in the assumption line. This also applies when the answer shows only dates: "today", "late" and "this week" depend on the time zone, so name it then too. "Today", "this week" and shift times are in that time zone.
- Date-only fields (delivery date, planned dates of an order) have no time zone: show them as stored.
- Minutes / 60 = hours.

## Figures

- **Every total, count and average comes from an aggregate query** (`SUM`, `COUNT`, `AVG`, `GROUP BY`) or from a calculation over the full result. Never add up rows by eye, never retype a number from memory.
- A number in the headline is the same number as in the table.
- **Open is not total.** When a count is about open items (incidents, orders, operations), take it from a query filtered on open; never take a total count and call it open.
- A ratio shows its parts: "87 % (412.5 h of 474 h)". Guard against dividing by zero.
- When a list returns exactly the limit (200), say it is cut and offer a narrower filter; do not count from it.
- When a figure is an approximation (finish date taken from the last time entry, utilisation including parallel entries), say so in the assumption line.

## Never

- Raw SOQL in the answer, unless the user asks.
- Salesforce Ids, unless the user asks.
- Charts when the client cannot render them; always keep the table.
- Claims that something was changed (see [read-only.md](read-only.md)).
