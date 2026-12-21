# 24Checklist recipes

Conventions: `{placeholders}` are filled by the caller; `{period}` is a SOQL date literal (`TODAY`, `YESTERDAY`, `THIS_WEEK`, `LAST_WEEK`, `THIS_MONTH`, `LAST_N_DAYS:7`) or a range written as two conditions. `{me}` / `{user_id}` come from [identity.md](../../../shared/identity.md). Record Ids from step 1 of a two-step recipe go into `IN (...)` in batches of at most 200.

---

### 1. Active checklists per object
**Ask like:** "Which checklists exist for operations?" / "Checklists on production orders" / "What checklists are there?"
**Inputs:** `{object}` sObject API name (map: operations -> `sfy24__Operation__c`, production orders -> `sfy24__ProductionOrder__c`, equipment -> `sfy24__Equipment__c`); omit the object condition for all objects.
**SOQL:**
```sql
-- fields: sfy24__Checklist__c
SELECT Name, sfy24__Applicable_Object__c, sfy24__Version__c, sfy24__Generate__c,
       sfy24__Confirmation_Mode__c, sfy24__Published__c, sfy24__Sort_Order__c,
       (SELECT Id FROM sfy24__Checklist_Checks2__r)
FROM sfy24__Checklist__c
WHERE sfy24__Active__c = TRUE AND sfy24__Applicable_Object__c = '{object}'
ORDER BY sfy24__Applicable_Object__c, sfy24__Sort_Order__c LIMIT 200
```
**Present as:** table Checklist | Object | Version | Generate | Confirmation | # checks (count of the subquery rows). Group by object when several.
**Notes:** Active = the version in use. If nothing is published (version management off) the filter above still works. Without an object, drop the object condition; for a "contains" match on the object use `LIKE '%Operation%'` and say so.

---

### 2. Checks of a checklist in order (with predecessor)
**Ask like:** "What checks are on the {name} checklist?" / "Show the steps of the pre-start checklist."
**Inputs:** `{checklist_name}` (active version).
**SOQL:**
```sql
-- fields: sfy24__ChecklistCheck__c, sfy24__Check__c
SELECT sfy24__Sort_Order__c, sfy24__Check2__r.Name, sfy24__Check2__r.sfy24__Type__c,
       sfy24__Check2__r.sfy24__Free_Input_Type__c, sfy24__Check2__r.sfy24__InputRequired__c,
       sfy24__Check2__r.sfy24__Range_From__c, sfy24__Check2__r.sfy24__Range_To__c,
       sfy24__Check2__r.sfy24__Treshold_Timer__c,
       sfy24__Predecessor__r.sfy24__Check2__r.Name,
       sfy24__Predecessor_Range_Value__c, sfy24__Predecessor_Value__c
FROM sfy24__ChecklistCheck__c
WHERE sfy24__Checklist2__r.Name = '{checklist_name}' AND sfy24__Checklist2__r.sfy24__Active__c = TRUE
ORDER BY sfy24__Sort_Order__c LIMIT 200
```
**Present as:** numbered table # | Check | Type / input type | Required | Limits (From-To) | Timer (min) | Needs first (predecessor check, with condition when set).
**Notes:** Two checklists with the same name: ask which (list Applicable_Object). Escalation rules: recipe 15.

---

### 3. Results for a record (two-step)
**Ask like:** "Show the checklist results of operation 0123" / "What was filled in on machine M-12?"
**Inputs:** `{object}`, `{record_name}`.
**SOQL:**
```sql
-- fields: sfy24__ChecklistResult__c, sfy24__CheckResult__c
-- 1. find the record Ids (field Name for ProductionOrder/Equipment/Team, Name for Operation)
SELECT Id, Name FROM {object} WHERE Name = '{record_name}' LIMIT 200

-- 2. checklist instances of those records, with their check answers
SELECT Name, sfy24__Checklist__r.Name, sfy24__Checklist_Version__c, sfy24__RelatedRecord__c,
       sfy24__Completed_On__c, sfy24__Completed_By__r.Name, sfy24__Comment__c,
       (SELECT sfy24__Check_Order__c, sfy24__Check__r.Name, sfy24__Value__c, sfy24__Value_Long__c,
               sfy24__Confirmed_By__r.Name, sfy24__Confirmed_On__c, sfy24__Comment__c
        FROM sfy24__CheckResults__r ORDER BY sfy24__Check_Order__c)
FROM sfy24__ChecklistResult__c
WHERE sfy24__RelatedRecord__c IN ({ids_from_step_1})
ORDER BY CreatedDate DESC LIMIT 200
```
**Present as:** one heading per checklist instance (Checklist, version, status Completed by X on date / Open), then a table Check | Value | Confirmed by | Confirmed on | Comment. Unanswered checks (Confirmed_On null) shown as "open".
**Notes:** Step 1 returns nothing: report the record as not found. Step 2 empty: retry with 15-character Ids, then report "no checklist generated yet for {record}". Long answers in `Value_Long__c` are HTML: show as plain text. Boolean values are shown as stored.

---

### 4. Results for a production order including its operations
**Ask like:** "Show the checklist results of PO-0042" / "Checklists for production order PO-0042 and its operations."
**Inputs:** `{po_name}`.
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c, sfy24__Operation__c, sfy24__ChecklistResult__c
-- 1a. the production order
SELECT Id, Name FROM sfy24__ProductionOrder__c WHERE Name = '{po_name}' LIMIT 200
-- 1b. its operations
SELECT Id, Name, sfy24__Subject__c, sfy24__Sequence__c
FROM sfy24__Operation__c WHERE sfy24__Production_Order__c IN ({po_ids_from_1a})
ORDER BY sfy24__Sequence__c LIMIT 200
-- 2. results for the PO and all its operations
SELECT Name, sfy24__Checklist__r.Name, sfy24__RelatedRecord__c, sfy24__Completed_On__c,
       sfy24__Completed_By__r.Name,
       (SELECT sfy24__Check_Order__c, sfy24__Check__r.Name, sfy24__Value__c,
               sfy24__Confirmed_By__r.Name, sfy24__Confirmed_On__c, sfy24__Comment__c
        FROM sfy24__CheckResults__r ORDER BY sfy24__Check_Order__c)
FROM sfy24__ChecklistResult__c
WHERE sfy24__RelatedRecord__c IN ({po_ids_from_1a},{operation_ids_from_1b})
ORDER BY sfy24__RelatedRecord__c, CreatedDate LIMIT 200
```
**Present as:** section "PO-0042" first, then one section per operation (Operation name + subject, in sequence order), each with its checklists as in recipe 3. Add a summary line: x of y checklists complete.
**Notes:** Map `RelatedRecord__c` back to PO/operation names from steps 1a/1b (no extra query needed). More than 200 operations: batch step 2. Sub production orders (`Parent_ProductionOrder__c`) are included only when the user asks; add them to step 1a with `WHERE sfy24__Parent_ProductionOrder__c IN (...)`.

---

### 5. My completed checklists in a period
**Ask like:** "What did I complete today?" / "Checklists I finished this week."
**Inputs:** `{user_id}` (resolved "me"), `{period}`.
**SOQL:**
```sql
-- fields: sfy24__ChecklistResult__c
SELECT Name, sfy24__Checklist__r.Name, sfy24__Checklist__r.sfy24__Applicable_Object__c,
       sfy24__RelatedRecord__c, sfy24__Completed_On__c, sfy24__Comment__c
FROM sfy24__ChecklistResult__c
WHERE sfy24__Completed_By__c = '{user_id}' AND sfy24__Completed_On__c = {period}
ORDER BY sfy24__Completed_On__c DESC LIMIT 200
```
**Present as:** table Completed on | Checklist | Record (resolved name) | Comment. Total count on top.
**Notes:** Resolve record names with the reverse pattern (group `RelatedRecord__c` by prefix; `Applicable_Object__c` tells which object to query). `Completed_By__c` is the user who confirmed the last check, which may differ from those who answered earlier checks: for "what did I do" combine with recipe 6. For a totals-only question use `SELECT COUNT(Id) FROM sfy24__ChecklistResult__c WHERE ...` instead.

---

### 6. Checks I confirmed
**Ask like:** "Which checks did I confirm today?" / "What have I filled in this week?" / "Checks confirmed by Jan."
**Inputs:** `{user_id}`, `{period}`.
**SOQL:**
```sql
-- fields: sfy24__CheckResult__c
SELECT sfy24__Confirmed_On__c, sfy24__Check__r.Name,
       sfy24__ChecklistResult__r.sfy24__Checklist__r.Name,
       sfy24__ChecklistResult__r.sfy24__RelatedRecord__c,
       sfy24__Value__c, sfy24__Comment__c
FROM sfy24__CheckResult__c
WHERE sfy24__Confirmed_By__c = '{user_id}' AND sfy24__Confirmed_On__c = {period}
ORDER BY sfy24__Confirmed_On__c DESC LIMIT 200
```
**Present as:** table Confirmed on | Check | Checklist | Record (resolved) | Value | Comment. Count per checklist on top.
**Notes:** Counts only: `SELECT sfy24__ChecklistResult__r.sfy24__Checklist__r.Name, COUNT(Id) FROM sfy24__CheckResult__c WHERE ... GROUP BY sfy24__ChecklistResult__r.sfy24__Checklist__r.Name`.

---

### 7. Open (unfinished) checklist results
**Ask like:** "Which checklists are still open?" / "Unfinished checklists for production orders." / "Open checks on PO-0042."
**Inputs:** optional `{object}` (checklist applicable object), optional `{period}` for creation date.
**SOQL:**
```sql
-- fields: sfy24__ChecklistResult__c, sfy24__Checklist__c
SELECT Name, sfy24__Checklist__r.Name, sfy24__Checklist__r.sfy24__Applicable_Object__c,
       sfy24__RelatedRecord__c, CreatedDate
FROM sfy24__ChecklistResult__c
WHERE sfy24__Completed_On__c = null
  AND sfy24__Checklist__r.sfy24__Applicable_Object__c = '{object}'
ORDER BY CreatedDate LIMIT 200
```
Totals per checklist:
```sql
SELECT sfy24__Checklist__r.Name, COUNT(Id) open_count FROM sfy24__ChecklistResult__c
WHERE sfy24__Completed_On__c = null GROUP BY sfy24__Checklist__r.Name
```
**Present as:** table Checklist | Record (resolved name) | Open since (CreatedDate) | Age in days. Oldest first.
**Notes:** Open = generated but not completed. Records without a generated instance do not appear. For the number of unanswered checks within an open result: `SELECT sfy24__ChecklistResult__c, COUNT(Id) FROM sfy24__CheckResult__c WHERE sfy24__Confirmed_On__c = null AND sfy24__ChecklistResult__c IN (...) GROUP BY sfy24__ChecklistResult__c`. Very old open results of inactive versions are often abandoned runs: mention when the checklist is not Active.

---

### 8. Open checklists for the operations of team X
**Ask like:** "Open checklists for team Assembly" / "What is still open for the packaging team?"
**Inputs:** `{team_name}` (resolve via [identity.md](../../../shared/identity.md) when it is ambiguous).
**SOQL:**
```sql
-- fields: sfy24__Operation__c, sfy24__ChecklistResult__c
-- 1. active operations of the team
SELECT Id, Name, sfy24__Subject__c, sfy24__Production_Order__r.Name, sfy24__Status__c
FROM sfy24__Operation__c
WHERE sfy24__Team__r.Name = '{team_name}' AND sfy24__Is_Closed__c = FALSE
ORDER BY sfy24__Production_Order__r.Name, sfy24__Sequence__c LIMIT 200
-- 2. open checklist instances for those operations
SELECT Name, sfy24__Checklist__r.Name, sfy24__RelatedRecord__c, CreatedDate
FROM sfy24__ChecklistResult__c
WHERE sfy24__RelatedRecord__c IN ({operation_ids_from_1}) AND sfy24__Completed_On__c = null
ORDER BY CreatedDate LIMIT 200
```
**Present as:** table Production order | Operation (subject) | Status | Checklist | Open since. Group by production order. State how many operations were scanned.
**Notes:** More than 200 operations: repeat step 2 per batch of 200 Ids. Include finished operations (drop the `Is_Closed__c` condition) only when asked. Sub-teams (`Parent_Team__c`) are not included unless requested; then add `OR sfy24__Team__r.sfy24__Parent_Team__r.Name = '{team_name}'`.

---

### 9. Out-of-range values in a period
**Ask like:** "Which checks were out of range this week?" / "Measurements outside limits yesterday." / "Escalations for the oven temperature check."
**Inputs:** `{period}`, optional `{check_name}` / `{checklist_name}`.
**Approach:** The app flags a breach when the numeric answer satisfies an escalation rule of its check (rules in `Check_Escalation_Value__c`; breach conditions in the [24checklist](../../../shared/products/24checklist/overview.md) domain model). `Value__c` is text, so SOQL cannot do the comparison: fetch rules, fetch answers, compare in the answer.
**SOQL:**
```sql
-- fields: sfy24__Check_Escalation_Value__c, sfy24__CheckResult__c, sfy24__Check__c
-- 1. rules of numeric checks
SELECT sfy24__Check__c, sfy24__Check__r.Name, Name, sfy24__Condition__c,
       sfy24__Single_Value__c, sfy24__Range_From__c, sfy24__Range_To__c, sfy24__Error_Instructions__c
FROM sfy24__Check_Escalation_Value__c
WHERE sfy24__Check__r.sfy24__Free_Input_Type__c = 'Numeric'
ORDER BY sfy24__Check__r.Name LIMIT 200
-- 2. numeric answers of those checks in the period
SELECT Name, sfy24__Check__c, sfy24__Check__r.Name, sfy24__Value__c, sfy24__Confirmed_On__c,
       sfy24__Confirmed_By__r.Name, sfy24__Comment__c,
       sfy24__ChecklistResult__r.sfy24__Checklist__r.Name, sfy24__ChecklistResult__r.sfy24__RelatedRecord__c
FROM sfy24__CheckResult__c
WHERE sfy24__Check__c IN ({check_ids_from_1}) AND sfy24__Confirmed_On__c = {period}
  AND sfy24__Value__c != null
ORDER BY sfy24__Confirmed_On__c DESC LIMIT 200
```
**Present as:** table Confirmed on | Check | Checklist | Record (resolved) | Value | Rule broken (e.g. "Greater than 80") | Confirmed by | Instructions. Only breaching rows. Add a count per check.
**Notes:** Convert `Value__c` to a number (decimal point; strip units) and apply each rule of that check: Greater than >, Greater or equal >=, Less than <, Less or equal <=, Equal =, Inside an interval From..To inclusive, Outside an interval `<= From or >= To`. If step 2 is capped at 200 say so and narrow the period or add `Check__c = ...`. Checks without escalation rules but with `Check__c.Range_From__c` / `Range_To__c`: treat values below From or above To as out of range and say the rule source is the check range. Legacy pre-migration data: `Checklist_Data__c` has numeric `Input_Amount__c` and stored `Range_From_Value__c` / `Range_To_Value__c`, so `WHERE Finished__c = {period}` plus a client-side comparison works there.

---

### 10. Timer breaches
**Ask like:** "Which checks missed their time limit?" / "Timer breaches this week." / "Overdue checks right now."
**Inputs:** `{period}` (applied to the deadline `TimerEnd__c`).
**SOQL:**
```sql
-- fields: sfy24__CheckResult__c, sfy24__Check__c
SELECT Name, sfy24__Check__r.Name, sfy24__Check__r.sfy24__Treshold_Timer__c,
       sfy24__TimerStart__c, sfy24__TimerEnd__c, sfy24__TimerFinished__c,
       sfy24__Confirmed_On__c, sfy24__Confirmed_By__r.Name,
       sfy24__ChecklistResult__r.sfy24__Checklist__r.Name,
       sfy24__ChecklistResult__r.sfy24__RelatedRecord__c
FROM sfy24__CheckResult__c
WHERE sfy24__Check__r.sfy24__Treshold_Timer__c != null AND sfy24__TimerEnd__c = {period}
ORDER BY sfy24__TimerEnd__c DESC LIMIT 200
```
**Present as:** table Check | Checklist | Record (resolved) | Deadline | Confirmed on | Late by (minutes) | Status. Status: "Confirmed late" when Confirmed_On > TimerEnd; "Still open and overdue" when Confirmed_On is null and TimerEnd is in the past; otherwise "On time". List only late and overdue rows plus counts.
**Notes:** SOQL cannot compare two fields, so lateness is computed per row. For "overdue right now" use `sfy24__TimerEnd__c < TODAY AND sfy24__Confirmed_On__c = null` (deadlines before today) or `{period}` = TODAY and compare with the current time. Count-up timers without threshold have no deadline and are excluded by the threshold filter. Whether a breach event was published depends on `Check__c.TimebreachEvent__c`; the stored timer fields are the source of truth.

---

### 11. Completion rate per checklist
**Ask like:** "Completion rate per checklist" / "How many checklists were finished last month?" / "Which checklist is most often left open?"
**Inputs:** `{period}` (on generation date), optional `{object}`.
**SOQL:**
```sql
-- fields: sfy24__ChecklistResult__c
SELECT sfy24__Checklist__r.Name checklist, COUNT(Id) total, COUNT(sfy24__Completed_On__c) completed
FROM sfy24__ChecklistResult__c
WHERE CreatedDate = {period}
GROUP BY sfy24__Checklist__r.Name
ORDER BY COUNT(Id) DESC LIMIT 200
```
**Present as:** table Checklist | Started | Completed | Open | Completion % (completed / total, one decimal), sorted by lowest rate. Overall total row.
**Notes:** `COUNT(field)` counts non-null values, so `completed` = results with a completion time. Versions of one checklist share a name: sum them (or keep versions apart when the user asks per version by grouping on `sfy24__Checklist__r.sfy24__Version__c` too). Results created in the period but still being worked on lower the rate: say so for current periods (TODAY, THIS_WEEK). Per object: add `AND sfy24__Checklist__r.sfy24__Applicable_Object__c = '{object}'`.

---

### 12. Average completion time per checklist
**Ask like:** "How long does the {name} checklist take?" / "Average completion time per checklist."
**Inputs:** `{period}` (on completion date), optional `{checklist_name}`.
**SOQL:**
```sql
-- fields: sfy24__ChecklistResult__c, sfy24__CheckResult__c
SELECT sfy24__Checklist__r.Name, CreatedDate, sfy24__Completed_On__c
FROM sfy24__ChecklistResult__c
WHERE sfy24__Completed_On__c = {period} AND sfy24__Checklist__r.Name = '{checklist_name}'
ORDER BY sfy24__Completed_On__c DESC LIMIT 200
```
Optional active-work time (first answer to last answer) for one result:
```sql
SELECT MIN(sfy24__Confirmed_On__c) first_answer, MAX(sfy24__Confirmed_On__c) last_answer
FROM sfy24__CheckResult__c WHERE sfy24__ChecklistResult__c = '{checklist_result_id}'
```
**Present as:** table Checklist | # completed | Average | Median | Longest (hours/minutes). State the basis: "from generation to completion".
**Notes:** SOQL has no date-difference aggregate: compute `Completed_On__c - CreatedDate` per row and average in the answer. CreatedDate is when the instance was generated (often at page load, not when work started), so it overstates the effort; offer the first-to-last-answer variant for a few results. Sample is capped at 200 rows: say "based on the 200 most recent".

---

### 13. Comments left on checks
**Ask like:** "What comments did operators leave this week?" / "Comments on PO-0042's checklists." / "Any remarks on the cleaning checklist?"
**Inputs:** `{period}`, optional `{checklist_name}` or two-step record Ids.
**SOQL:**
```sql
-- fields: sfy24__CheckResult__c, sfy24__ChecklistResult__c
-- check-level comments
SELECT sfy24__Confirmed_On__c, sfy24__Check__r.Name, sfy24__Comment__c, sfy24__Confirmed_By__r.Name,
       sfy24__ChecklistResult__r.sfy24__Checklist__r.Name, sfy24__ChecklistResult__r.sfy24__RelatedRecord__c
FROM sfy24__CheckResult__c
WHERE sfy24__Comment__c != null AND sfy24__Confirmed_On__c = {period}
ORDER BY sfy24__Confirmed_On__c DESC LIMIT 200
-- general comments at checklist level
SELECT sfy24__Completed_On__c, sfy24__Checklist__r.Name, sfy24__Completed_By__r.Name,
       sfy24__RelatedRecord__c, sfy24__Comment__c
FROM sfy24__ChecklistResult__c
WHERE sfy24__Comment__c != null AND sfy24__Completed_On__c = {period}
ORDER BY sfy24__Completed_On__c DESC LIMIT 200
```
**Present as:** two tables, "Check comments" (Date | Check | Checklist | Record | Comment | By) and "Checklist comments" (Date | Checklist | Record | Comment | By). Comments quoted verbatim, shortened to ~200 characters.
**Notes:** For a record: add `AND sfy24__ChecklistResult__r.sfy24__RelatedRecord__c IN ({ids})` (step 1 as in recipe 3). Long text fields (`Comment__c` is a long text area) cannot be filtered in SOQL beyond null checks, so keyword search ("leak") is done on the returned rows.

---

### 14. Version history of a checklist
**Ask like:** "Which versions does the {name} checklist have?" / "When did the checklist change?" / "Which version was used for PO-0042?"
**Inputs:** `{checklist_name}`.
**SOQL:**
```sql
-- fields: sfy24__Checklist__c, sfy24__ChecklistResult__c
-- 1. find one version and its lineage root
SELECT Id, Name, sfy24__Version__c, sfy24__Version_Source_Alpha__c
FROM sfy24__Checklist__c WHERE Name = '{checklist_name}' LIMIT 200
-- 2. all versions of the lineage ({alpha_id} = Version_Source_Alpha__c from step 1, or the Id itself when it is null)
SELECT Name, sfy24__Version__c, sfy24__Active__c, sfy24__Published__c, CreatedDate,
       CreatedBy.Name, LastModifiedDate, sfy24__Version_Source__r.sfy24__Version__c
FROM sfy24__Checklist__c
WHERE Id = '{alpha_id}' OR sfy24__Version_Source_Alpha__c = '{alpha_id}'
ORDER BY sfy24__Version__c LIMIT 200
-- 3. optional: usage per version
SELECT sfy24__Checklist__r.sfy24__Version__c, COUNT(Id) results FROM sfy24__ChecklistResult__c
WHERE sfy24__Checklist__c IN ({version_ids_from_2}) GROUP BY sfy24__Checklist__r.sfy24__Version__c
```
**Present as:** table Version | Active | Published | Created | Created by | Cloned from | Results. Mark the active version.
**Notes:** The first version has `Version__c` empty or lowest and no `Version_Source_Alpha__c`. Version differences (added or removed checks) need recipe 2 per version and a comparison of the check names. "Version used for a record": use recipe 3, which shows `Checklist_Version__c`.

---

### 15. Escalation limits of a check or checklist
**Ask like:** "What are the limits for the {check} check?" / "Which checks on the {name} checklist have escalation rules?"
**Inputs:** `{checklist_name}` or `{check_name}`.
**SOQL:**
```sql
-- fields: sfy24__Check_Escalation_Value__c, sfy24__ChecklistCheck__c
-- by checklist: 1. checks on the checklist
SELECT sfy24__Check2__c, sfy24__Check2__r.Name, sfy24__Sort_Order__c
FROM sfy24__ChecklistCheck__c
WHERE sfy24__Checklist2__r.Name = '{checklist_name}' AND sfy24__Checklist2__r.sfy24__Active__c = TRUE
ORDER BY sfy24__Sort_Order__c LIMIT 200
-- 2. rules of those checks (or WHERE sfy24__Check__r.Name = '{check_name}')
SELECT sfy24__Check__r.Name, Name, sfy24__Condition__c, sfy24__Single_Value__c,
       sfy24__Range_From__c, sfy24__Range_To__c, sfy24__Error_Instructions__c
FROM sfy24__Check_Escalation_Value__c
WHERE sfy24__Check__c IN ({check_ids_from_1})
ORDER BY sfy24__Check__r.Name LIMIT 200
```
**Present as:** table Check | Rule (e.g. "Greater than 80", "Outside 10 - 20") | What to do (error instructions).
**Notes:** Rules describe when a breach is raised, not the allowed zone: "Greater than 80" means values above 80 escalate. Checks with only `Range_From__c` / `Range_To__c` on the check itself (no rules) use that range; mention it.

---

### 16. Filter rules of a checklist (where does it show)
**Ask like:** "On which records does the {name} checklist appear?" / "Why does record X not show the checklist?"
**Inputs:** `{checklist_name}`.
**SOQL:**
```sql
-- fields: sfy24__Checklist__c, sfy24__Checklist_Filter_Rule__c
SELECT Name, sfy24__Applicable_Object__c, sfy24__Filter_Apply__c, sfy24__Filter_Logic__c,
       (SELECT sfy24__Rule_Row__c, sfy24__Field__c, sfy24__Operator__c, sfy24__Value_Field__c,
               sfy24__Input__c, sfy24__Lookup_field__c
        FROM sfy24__Checklist_Filter_Rules__r ORDER BY sfy24__Rule_Row__c)
FROM sfy24__Checklist__c
WHERE Name = '{checklist_name}' AND sfy24__Active__c = TRUE LIMIT 200
```
**Present as:** sentence "{Checklist} shows on {object} when {All/Any/logic} of:" followed by a table Row | Field | Operator | Value (or "field {Input}" when Value_Field is Field).
**Notes:** For "why not on record X": fetch the record (`SELECT <tested fields> FROM <object> WHERE Name = '{record}'`, two-step step 1) and evaluate each rule; with `Custom` apply `Filter_Logic__c` over the row numbers. No rules = shown on every record of the object.
