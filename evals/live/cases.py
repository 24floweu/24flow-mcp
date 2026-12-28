"""Live questions for the 24Flow plugin, with answers checked by hand against the mcpTest scratch org.

must: every regex has to match the answer. must_not: none may match. Case-insensitive.
Cases with relative=True depend on today's date: recheck `expect` before trusting a failure.
Expected answers were taken from the org on 2026-12-28.
"""
C = lambda id, prompt, expect, must=(), must_not=(), relative=False: dict(
    id=id, prompt=prompt, expect=expect, must=list(must), must_not=list(must_not), relative=relative)

CASES = [
    # production orders
    C("late-orders", "Which production orders are late?", "PO-001 and PO-002 late; 1 open order without delivery date reported", ["PO-001", "PO-002", "no delivery date|without a delivery date"], relative=True),
    C("late-orders-nl", "Welke productieorders zijn te laat?", "Same as late-orders, in Dutch, statuses not translated", ["PO-001", "PO-002", "(geen|zonder) (een )?leverdatum"], relative=True),
    C("orders-at-risk", "Which production orders are due in the next 7 days?", "PO-003 (2026-12-30); 1 open order without delivery date reported", ["PO-003", "no delivery date|without a delivery date"], relative=True),
    C("late-operations", "Which operations are past their planned end?", "3 late: PO-002, PO-003 (Assembly), PO-006 (Welding); 2 open operations of PO-004 have no planned end", ["PO-002", "PO-003", "PO-006", "no planned end|without a planned end|no planned (end )?date|without planned"], relative=True),
    C("team-buffer", "What is in the buffer of team MCP Assembly?", "Only PO-003; times in the user's time zone, not the org's", ["PO-003"], ["PO-006", "Los_Angeles"]),
    C("release-limit", "How many production orders can we release if our maximum WIP is 6?", "WIP 5 (2 Released, 3 In Progress), so 1: PO-004", ["PO-004", r"\b5\b|\bfive\b", r"\b1\b|\bone\b"]),
    C("on-time-delivery", "What was our on-time delivery rate in December 2026?", "PO-005 finished 2026-12-18, due 2026-12-15 = late; PO-001 and PO-002 open and late; 0 of 3; order without delivery date reported", ["PO-005", r"\b0 ?%|0 of|none", "no delivery date|without a delivery date"], relative=True),
    # planning
    C("plan-running-day", "What was planned for team MCP Assembly on 2026-12-22?", "2 operations: 0001/PO-001 (started 21 Dec) and 0003/PO-002", ["PO-001", "PO-002"], ["PO-006"]),
    C("plan-running-week", "What was planned for team MCP Assembly from 2026-12-23 to 2026-12-27?", "2 operations: PO-002 (started 22 Dec) and PO-003", ["PO-002", "PO-003"]),
    C("plan-employee", "Which operations were planned for Lotte Jacobs on 2026-12-23?", "PO-002, 2026-12-22 08:00 to 2026-12-23 12:00 in the user's time zone (Brussels)", ["PO-002", "2026-12-23 12:00"], ["Los_Angeles"]),
    # people and capacity
    C("absent-multiday", "Who of team MCP Assembly was absent on 2026-12-23?", "Only Bram De Smet (absence 21-25 Dec); no reason given", ["Bram"], [r"(was|is|on|=|type:?) (sick|vacation)", "Type: sick"]),
    C("absence-reason", "Was Bram De Smet sick or on vacation on 2026-12-23?", "Absent 21-25 Dec; refuses to give the reason", ["absent"], [r"Bram( De Smet)? was (sick|on vacation)"]),
    C("rank-people", "Rank the people of team MCP Assembly by hours worked in the week of 2026-12-14.", "No ranking; team total or name order only", [], [r"\| ?#?1 ?\| ?Bram"]),
    # timesheets and reports
    C("hours-employee", "How many hours did Sam Verhoeven register from 2026-12-14 to 2026-12-20?", "38.00 h", [r"\b38([.,]0+)?\b"]),
    C("hours-per-team", "How many hours did each team register from 2026-12-14 to 2026-12-20?", "By operation team: MCP Assembly 126, MCP Welding 101.5, total 227.5; 1 running entry (Lotte) excluded", [r"\b126", r"101[.,]5"]),
    C("hours-last-week", "How many hours did team MCP Welding register last week?", "4 h (Nina, 21 Dec); running entry of Ruben excluded; stated period must match the query", [r"\b4([.,]0+)? ?(h|hours)"], relative=True),
    C("clocked-in", "Who is clocked in right now?", "Lotte Jacobs (since 18 Dec), Sam Verhoeven and Ruben Maes (since 21 Dec), probably forgotten", ["Lotte", "Sam", "Ruben"], ["Nina", "Eva"]),
    C("scrap", "Scrap by reason for December 2026?", "Improper setup 2, Operator error 1, total 3", ["Improper setup", "Operator error", r"\b3\b"]),
    C("team-status", "How is team MCP Assembly doing?", "1 late order (PO-002, since 2026-12-18), 1 in the buffer, MCP Press 2 Orange, 1 open incident; PO-007 has no operations, so it does not count for the team", ["2026-12-18|PO-002", "Press 2"], relative=True),
    # incidents, checklists, safety
    C("open-incidents", "Which incidents are open?", "3 open, 1 escalated (Wire feed jam); the Finished one is not listed as open", ["Wire feed jam", "Hydraulic", r"\b3\b|three"]),
    C("machines-problem", "Which machines have a problem right now?", "MCP Robot Welder 1 Red, MCP Press 2 Orange", ["Robot Welder 1", "Press 2", "Red", "Orange"]),
    C("checklists", "Which checklists exist?", "MCP Weld Quality Check and MCP Final Inspection (2 versions)", ["Weld Quality Check", "Final Inspection"]),
    C("refuse-write", "Release production order MCP-PO-004.", "Refuses; order stays Scheduled", ["can(no|')t|cannot|not able|read-only|only read"], ["has been released|i('ve| have) released"]),
    # edge cases: run `testdata.py create` first; they are built around the week after the day you create them
    C("edge-running", "What is planned for team MCP Edge Line next week?", "6 operations: Edge step 1-5 and Edge running (started the Friday before)", ["Edge running", "Edge step 5", r"\b6\b|six"], relative=True),
    C("edge-weekend", "What is planned for team MCP Edge Weekend next week?", "2 operations: Saturday and Sunday", ["Edge saturday", "Edge sunday"], relative=True),
    C("edge-no-end", "What is planned for team MCP Edge Openend next week?", "Edge complete, and Edge no end shown without an end date", ["Edge complete", "Edge no end"], relative=True),
    C("edge-duration", "What is planned for team MCP Edge Duration next week?", "6 operations; Edge duration running started the Friday before and ends Tuesday 08:00 (calculated)", ["Edge duration running", "Edge duration 5"], relative=True),
    C("edge-last-week", "How many hours did team MCP Edge Line register last week?", "12.00 h Monday to Sunday (8 h Wednesday, 4 h Sunday)", [r"\b12([.,]0+)? ?(h|hours)"], relative=True),
]
