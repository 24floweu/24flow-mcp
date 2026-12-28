# Live tests

Real questions asked to the plugin against a scratch org, with answers we know are right. The cases one folder up run without a connector; these run with real data.

## Run

```
python3 evals/live/run_live.py                          # all 28 cases, about 5 minutes
python3 evals/live/run_live.py late-orders plan-employee # only these
python3 evals/live/run_live.py --plugin <other copy>    # compare with another version
```

To compare with a committed version: `git archive <commit> plugins/24flow | tar -x -C <empty folder>`, then `--plugin <empty folder>/plugins/24flow`.

- Needs: `sf` logged in to the org (default alias `mcpTest`, expires 2027-01-20), `npx`, and the `claude` CLI.
- Read-only. It uses the local Salesforce DX MCP server, not the hosted one, so no Flex Credits. The script refuses org aliases containing "fdo". Every case is a Claude session and counts towards your Claude usage.
- PASS only means the expected words are in the answer. **Read the saved answers** (the script prints the folder): on 2026-12-28 everything passed while two answers used the wrong time zone.
- `NOT RUN` means the session itself failed, for example because the Claude session limit was reached. Wait and rerun those cases.
- Cases marked `relative` in `cases.py` depend on today's date. Recheck the expected answer first when one fails.

## Test data in mcpTest

- Teams MCP Assembly and MCP Welding, orders MCP-PO-001 to 006, plus `MCP-PO-007-NODATE` (In Progress, no delivery date).
- Edge cases, all named "MCP Edge ...": `python3 evals/live/testdata.py create` (about 80 seconds) or `delete`. They are built around the week after the day you run it, so run `create` again before testing in a later week. The planner view "MCP Edge Duration Planning" has no team filter, so planning answers for other teams may mention it.
- User time zone Europe/Brussels, user locale en_US (weeks start on Sunday), org time zone America/Los_Angeles.

## Results 2026-12-28: without and with the fixes

"Without" is commit 0efd2e8, "with" is the final, small version (8 plugin files). Answers were read, not only checked on keywords.

| Case | Without fixes | With fixes |
|---|---|---|
| late-orders | 0 of 2 runs mention the order without a delivery date | 3 of 3 |
| edge-duration (6 operations, planner uses duration) | 3 runs, always "5 operations": once wrongly "nothing earlier runs on", once with the sixth listed apart, once with a warning | 6 in 3 of 3 runs |
| edge-running (6 operations, normal end dates, two planner views) | 6 in 1 run, 5 with a warning in 1 run, 1 run did not reach the org | 6 in 3 of 3 runs |
| edge-weekend (Saturday and Sunday) | Sunday missing in 1 of 2 runs | 3 of 3 correct |
| edge-last-week (12 h, of which 4 h on Sunday) | 8 h in 2 of 2 runs, labelled Monday to Sunday | 12 h in 2 of 2 runs |
| edge-no-end | correct in 2 of 2 runs | correct in 2 of 2 runs |
| The other 22 cases | not all run | correct |

The 6 cases without a connector (one folder up) were run by hand on the final version and behaved as expected. No answer used the org's time zone (2 of 22 did before) and no query used a week literal.

## What was wrong

1. **Late orders** left out orders without a delivery date without saying so.
2. **Duration-based planning** filtered on the start only. This gives exactly the reported "5 instead of 6". Whether the FDO planner uses duration has not been checked.
3. **`THIS_WEEK`, `LAST_WEEK`, `NEXT_WEEK`** start on Sunday for some users, while answers say Monday to Sunday. One rule in `shared/soql-conventions.md` now overrules them, also where a recipe still names them.
4. **Time zone** sometimes fell back to the org's.

## Not tested

- The FDO, the hosted MCP server and a non-admin user.
- The team-status line for orders without a delivery date: `MCP-PO-007-NODATE` has no operations, so it belongs to no team.
- Several resources per event, Schedule4MTO capacity, material shortages, lists over 200 rows: no data in mcpTest.

## Known gaps, not fixed

- Recorded time off (`sfy24__Time_Off__c`, not in mcpTest) only finds time off that starts in the period. Absences in Employee Planning do use an overlap and are tested.
- The skill has no rule for the planner's team filter (`Resource_Filter_JSON__c`), so the plugin can show work that a planner view hides.
- Planning questions take 5 to 9 queries each.
