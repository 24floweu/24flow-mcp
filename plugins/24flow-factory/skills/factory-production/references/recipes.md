# Production recipes

Conventions: `{teamId}`, `{employeeId}` come from `24flow-identity`; `{poName}` is the exact production order `Name`; `{period}` is a SOQL date literal. All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. Picklist values are stored values (see the `factory-context` status reference).

### 1. Open production orders by status

**Ask like:** "which production orders are open" · "how many orders are in progress" · "released orders overview"
**Inputs:** optional `{status}` (stored value: `Scheduled`, `Released`, `In_Progress`)
**SOQL (counts):**
```sql
-- fields: sfy24__ProductionOrder__c
SELECT sfy24__ProductionOrder_Status__c status, COUNT(Id) n
FROM sfy24__ProductionOrder__c
WHERE sfy24__ProductionOrder_Status__c != 'Done'
GROUP BY sfy24__ProductionOrder_Status__c
```
**SOQL (list):**
```sql
-- fields: sfy24__ProductionOrder__c, Account, Product2
SELECT Name, sfy24__ProductionOrder_Status__c, sfy24__Account__r.Name, sfy24__Product__r.Name, sfy24__Quantity__c,
       sfy24__Priority__c, sfy24__Planned_Start__c, sfy24__Planned_End__c, sfy24__Delivery_Date__c
FROM sfy24__ProductionOrder__c
WHERE sfy24__ProductionOrder_Status__c = '{status}'
ORDER BY sfy24__Delivery_Date__c, sfy24__Priority__c
LIMIT 200
```
**Present as:** counts table first (Status label "In Progress" for `In_Progress`, Count, Total), then the list: PO, Customer, Product, Qty, Delivery date, Priority.
**Notes:** without `{status}` use `!= 'Done'`. Sub-orders are separate rows (`sfy24__Parent_ProductionOrder__c`); add `AND sfy24__Parent_ProductionOrder__c = NULL` to show main orders only.

### 2. Late production orders

**Ask like:** "late production orders" · "which orders are past their delivery date" · "orders at risk this week"
**Inputs:** none (optional `{teamId}` handled in Notes)
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c
SELECT Name, sfy24__ProductionOrder_Status__c, sfy24__Account__r.Name, sfy24__Product__r.Name,
       sfy24__Delivery_Date__c, sfy24__Planned_End__c, sfy24__Priority__c, sfy24__Capacity_Problem__c
FROM sfy24__ProductionOrder__c
WHERE sfy24__Delivery_Date__c < TODAY AND sfy24__ProductionOrder_Status__c != 'Done' AND sfy24__IsFinished__c = FALSE
ORDER BY sfy24__Delivery_Date__c
LIMIT 200
```
**Present as:** columns PO, Customer, Product, Status, Delivery date, Days late (today minus delivery date), Capacity problem. Headline count and oldest.
**Notes:** "at risk" = `sfy24__Delivery_Date__c = NEXT_N_DAYS:7` with the same status filter. To see why an order is late, run recipe 3. For one team: orders with open operations of the team need `Id IN (SELECT sfy24__Production_Order__c FROM sfy24__Operation__c WHERE sfy24__Team__c = '{teamId}' AND sfy24__Is_Finished__c = FALSE)` (one semi-join on another object, allowed).

### 3. Production order detail with operations

**Ask like:** "show PO-0042" · "status of order 17 with all operations" · "what is left on PO-0042"
**Inputs:** `{poName}`
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c, sfy24__Operation__c, sfy24__Team__c
SELECT Name, sfy24__ProductionOrder_Status__c, sfy24__Account__r.Name, sfy24__Product__r.Name, sfy24__Quantity__c,
       sfy24__Order_Date__c, sfy24__Released_Date__c, sfy24__Planned_Start__c, sfy24__Planned_End__c, sfy24__Delivery_Date__c,
       sfy24__IsReleased__c, sfy24__IsFinished__c, sfy24__Parent_ProductionOrder__r.Name, sfy24__Project_Manager__r.Name,
       sfy24__WIP_Control_System_PO__c, sfy24__Remarks__c,
       (SELECT sfy24__Sequence__c, sfy24__Subject__c, sfy24__Status__c, sfy24__Team__r.Name, sfy24__Is_Finished__c,
               sfy24__Percentage_completion__c, sfy24__Quantity_Completed__c, sfy24__Quantity_Required__c,
               sfy24__Estimated_Duration__c, sfy24__Duration_Type__c, sfy24__Start_Date__c, sfy24__End_Date__c
        FROM sfy24__Operations__r ORDER BY sfy24__Sequence__c)
FROM sfy24__ProductionOrder__c
WHERE Name = '{poName}'
```
**Present as:** a header block (customer, product, qty, status, dates) and an operations table: Seq, Operation, Team, Status, % done, Qty done/required, Est. hours, Planned end. Count finished/total operations in the headline.
**Notes:** if no row, retry with `Name LIKE '%{poName}%'` and list matches. Sub-orders: `SELECT Name, sfy24__ProductionOrder_Status__c FROM sfy24__ProductionOrder__c WHERE sfy24__Parent_ProductionOrder__r.Name = '{poName}'`. Actual hours per operation: `factory-time` recipe 7. Remarks is HTML: strip tags or omit unless asked.

### 4. Operations of a team by status

**Ask like:** "which operations are in progress for team Assembly" · "open operations of Welding" · "operations on hold in my team"
**Inputs:** `{teamId}`, optional `{operationStatus}` (stored value, e.g. `In Progress`)
**SOQL (counts):**
```sql
-- fields: sfy24__Operation__c
SELECT sfy24__Status__c status, COUNT(Id) n
FROM sfy24__Operation__c
WHERE sfy24__Team__c = '{teamId}' AND sfy24__Is_Finished__c = FALSE
GROUP BY sfy24__Status__c
```
**SOQL (list):**
```sql
-- fields: sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Production_Order__r.Name, sfy24__Production_Order__r.sfy24__Delivery_Date__c, sfy24__Sequence__c, sfy24__Subject__c,
       sfy24__Status__c, sfy24__Percentage_completion__c, sfy24__Quantity_Completed__c, sfy24__Quantity_Required__c,
       sfy24__Estimated_Duration__c, sfy24__Duration_Type__c, sfy24__End_Date__c
FROM sfy24__Operation__c
WHERE sfy24__Team__c = '{teamId}' AND sfy24__Status__c = '{operationStatus}' AND sfy24__Is_Finished__c = FALSE
ORDER BY sfy24__Production_Order__r.sfy24__Delivery_Date__c, sfy24__Sequence__c
LIMIT 200
```
**Present as:** counts table by status, then list: PO, Seq, Operation, Status, %, Qty, Est. hours, Delivery date.
**Notes:** the status value is `In Progress` with a space (the category field `Status_Category__c` uses `InProgress`). For all open work drop the status filter. Clusters: add the child cells with `OR sfy24__Team__r.sfy24__Parent_Team__c = '{teamId}'`. Who is clocked in on them: `factory-time` recipe 9.

### 5. Team buffer (waiting to be worked)

**Ask like:** "what's in the buffer of team Welding" · "what is waiting for Assembly" · "queue of my team"
**Inputs:** `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Operation_Routing__c, sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__ProductionOrder__r.Name, sfy24__ProductionOrder__r.sfy24__Delivery_Date__c, sfy24__Sequence__c,
       sfy24__To__r.Name, sfy24__Polca_Cards_Required__c, sfy24__Time_Required_From_To_Min__c, sfy24__canClaimCapacity__c,
       (SELECT sfy24__Sequence__c, sfy24__Subject__c, sfy24__Status__c, sfy24__Estimated_Duration__c, sfy24__Duration_Type__c
        FROM sfy24__Operations__r ORDER BY sfy24__Sequence__c)
FROM sfy24__Operation_Routing__c
WHERE sfy24__From__c = '{teamId}' AND sfy24__Status__c = 'INBUFFER'
ORDER BY sfy24__ProductionOrder__r.sfy24__Delivery_Date__c, sfy24__Sequence__c
LIMIT 200
```
**Present as:** one row per routing: PO, Delivery date, Operations (subject list), Est. hours (sum, converted), Next team (`To`), Cards required, Can claim (yes/no). Headline: "Welding buffer: 6 hand-overs, 14.5 est. hours".
**Notes:** buffer = released work waiting to be claimed by the From team. Cards/time are taken from the loop between From and To (recipe 8). `canClaimCapacity__c` is a formula: true when work is released and capacity is available. Do not list routings with `To__c` = team as buffer.

### 6. Team work in process

**Ask like:** "what is team Welding working on" · "in process for Assembly" · "current WIP of my team"
**Inputs:** `{teamId}`
**SOQL (own work in process):**
```sql
-- fields: sfy24__Operation_Routing__c, sfy24__Operation__c
SELECT sfy24__ProductionOrder__r.Name, sfy24__ProductionOrder__r.sfy24__Delivery_Date__c, sfy24__Sequence__c, sfy24__To__r.Name,
       sfy24__Polca_Cards_Required__c, sfy24__Time_Required_From_To_Min__c,
       (SELECT sfy24__Sequence__c, sfy24__Subject__c, sfy24__Status__c, sfy24__Is_Finished__c, sfy24__Percentage_completion__c
        FROM sfy24__Operations__r ORDER BY sfy24__Sequence__c)
FROM sfy24__Operation_Routing__c
WHERE sfy24__From__c = '{teamId}' AND sfy24__Status__c = 'INPROCESS'
ORDER BY sfy24__ProductionOrder__r.sfy24__Delivery_Date__c, sfy24__Sequence__c
LIMIT 200
```
**SOQL (capacity claimed by the team from its loops, show separately):**
```sql
-- fields: sfy24__Operation_Routing__c
SELECT sfy24__ProductionOrder__r.Name, sfy24__From__r.Name, sfy24__Polca_Cards_Required__c, sfy24__Time_Required_From_To_Min__c
FROM sfy24__Operation_Routing__c
WHERE sfy24__To__c = '{teamId}' AND sfy24__Status__c = 'INPROCESS'
ORDER BY sfy24__ProductionOrder__r.Name
LIMIT 200
```
**Present as:** first table "Working on" (PO, Operations with status and %, Next team, Delivery date). Second table, only if non-empty, "Capacity claimed from this team's loops" (PO, From team, Cards, Minutes).
**Notes:** combine with recipe 5 for "buffer and in process". People currently clocked in: `factory-time` recipe 9.

### 7. WIP per team (counts)

**Ask like:** "WIP per team" · "how many orders in buffer per team" · "where is the bottleneck"
**Inputs:** none
**SOQL (routings per team and status):**
```sql
-- fields: sfy24__Operation_Routing__c, sfy24__Team__c
SELECT sfy24__From__r.Name team, sfy24__Status__c status, COUNT(Id) routings
FROM sfy24__Operation_Routing__c
WHERE sfy24__Status__c IN ('EXPECTED', 'INBUFFER', 'INPROCESS')
GROUP BY sfy24__From__r.Name, sfy24__Status__c
ORDER BY sfy24__From__r.Name
```
**SOQL (open operations and estimated duration behind them):**
```sql
-- fields: sfy24__Operation__c, sfy24__Operation_Routing__c
SELECT sfy24__Team__r.Name team, sfy24__Operation_Routing__r.sfy24__Status__c status, sfy24__Duration_Type__c unit,
       COUNT(Id) ops, SUM(sfy24__Estimated_Duration__c) est
FROM sfy24__Operation__c
WHERE sfy24__Is_Finished__c = FALSE AND sfy24__Operation_Routing__r.sfy24__Status__c IN ('INBUFFER', 'INPROCESS')
GROUP BY sfy24__Team__r.Name, sfy24__Operation_Routing__r.sfy24__Status__c, sfy24__Duration_Type__c
ORDER BY sfy24__Team__r.Name
```
**Present as:** pivot rows teams, columns Expected / In buffer / In process (routings), and a second column group with operations and estimated hours (minutes divided by 60 and added to hours). Total row. Highlight the team with the largest buffer.
**Notes:** the Team Cockpit workload uses the same statuses on `From__c`. The estimate sums `Estimated_Duration__c`, not remaining time. Capacity percentages configured per team exist on `sfy24__Team__c` (`CapacityInBuffer__c`, etc.) but are display thresholds, not measurements.

### 8. POLCA paired cells with free cards

**Ask like:** "which POLCA loops have free cards" · "free cards between Welding and Assembly" · "is the loop from Cutting full"
**Inputs:** optional `{teamId}` (From team)
**SOQL:**
```sql
-- fields: sfy24__POLCA_Paired_Cell__c, sfy24__Team__c
SELECT sfy24__From__r.Name, sfy24__To__r.Name, sfy24__NumberCards__c, sfy24__Claimed_Cards__c, sfy24__AvailableCards__c,
       sfy24__Time_representing_minutes__c, sfy24__Claimed_Time__c, sfy24__AvailableTime__c, sfy24__Status__c
FROM sfy24__POLCA_Paired_Cell__c
WHERE sfy24__Status__c = 'Free' AND sfy24__From__c = '{teamId}'
ORDER BY sfy24__From__r.Name, sfy24__To__r.Name
LIMIT 200
```
**Present as:** columns From, To, Cards (total / claimed / available), Minutes (total / claimed / available), Status. Total of available cards.
**Notes:** drop the `From__c` filter for all loops; use `sfy24__Status__c = 'Used'` to show full loops. A loop is card-based (`AvailableCards__c`) or time-based (`AvailableTime__c`) depending on the PO's WIP control system (`POLCA` vs `POLCA Time`): show the relevant pair, or both.

### 9. Operations started but not finished

**Ask like:** "operations in progress" · "what has been started but is not finished" · "open work on the floor"
**Inputs:** optional `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Operation__c, sfy24__Team__c
SELECT sfy24__Production_Order__r.Name, sfy24__Team__r.Name, sfy24__Sequence__c, sfy24__Subject__c, sfy24__Status__c,
       sfy24__Percentage_completion__c, sfy24__Quantity_Completed__c, sfy24__Quantity_Required__c, sfy24__End_Date__c
FROM sfy24__Operation__c
WHERE sfy24__Status__c = 'In Progress' AND sfy24__Is_Finished__c = FALSE AND sfy24__Team__c = '{teamId}'
ORDER BY sfy24__End_Date__c
LIMIT 200
```
**Present as:** columns PO, Team, Operation, % done, Qty done/required, Planned end; count per team when no team was given.
**Notes:** also treat operations with `sfy24__Percentage_completion__c > 0` or `sfy24__Quantity_Completed__c > 0` and not finished as started when `Status__c` is still `New`; mention it only if such rows exist. Remove the team filter for the whole plant.

### 10. Who worked on (or is assigned to) a production order

**Ask like:** "who worked on PO-0042" · "which employees are planned on order 17" · "people involved in this order"
**Inputs:** `{poName}`
**SOQL (actual, hours per employee):**
```sql
-- fields: sfy24__Time_Entry__c, sfy24__Operation__c
SELECT sfy24__Employee__r.Name emp, SUM(sfy24__DurationMinutes__c) mins, MAX(sfy24__Start__c) lastStart
FROM sfy24__Time_Entry__c
WHERE (sfy24__ProductionOrder__r.Name = '{poName}' OR sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}')
  AND sfy24__Stop__c != NULL
GROUP BY sfy24__Employee__r.Name
ORDER BY SUM(sfy24__DurationMinutes__c) DESC
```
**SOQL (planned assignments):**
```sql
-- fields: sfy24__Operation_Employee__c, sfy24__Operation__c
SELECT sfy24__Employee__r.Name, sfy24__Operation__r.sfy24__Subject__c, sfy24__Team__r.Name,
       sfy24__Planned_Start_Date__c, sfy24__Planned_End_Date__c
FROM sfy24__Operation_Employee__c
WHERE sfy24__Operation__r.sfy24__Production_Order__r.Name = '{poName}'
ORDER BY sfy24__Planned_Start_Date__c
LIMIT 200
```
**Present as:** two tables, "Worked (actual hours)" with Total row and "Planned" with dates. Say which is empty.
**Notes:** the same actual query with period and details is `factory-time` recipe 16. Running entries are excluded from the hours; add them via `sfy24__Stop__c = NULL`.

### 11. My assigned operations

**Ask like:** "what operations are planned for me" · "my work today" · "operations assigned to Jan Peeters"
**Inputs:** `{employeeId}`
**SOQL:**
```sql
-- fields: sfy24__Operation_Employee__c, sfy24__Operation__c
SELECT sfy24__Operation__r.sfy24__Production_Order__r.Name, sfy24__Operation__r.sfy24__Subject__c, sfy24__Operation__r.sfy24__Status__c,
       sfy24__Team__r.Name, sfy24__Planned_Start_Date__c, sfy24__Planned_End_Date__c
FROM sfy24__Operation_Employee__c
WHERE sfy24__Employee__c = '{employeeId}' AND sfy24__Operation__r.sfy24__Is_Finished__c = FALSE
ORDER BY sfy24__Planned_Start_Date__c
LIMIT 200
```
**Present as:** columns Planned start, PO, Operation, Team, Status, Planned end.
**Notes:** assignments come from planning; employees can also work on operations without assignment (see time entries). For today only add `AND sfy24__Planned_Start_Date__c = TODAY`.

### 12. Employees with a skill

**Ask like:** "who can weld" · "employees with skill TIG welding level 3 or higher" · "who has the forklift skill"
**Inputs:** `{skillName}`, optional `{levels}` e.g. `'Level 3', 'Level 4'`
**SOQL:**
```sql
-- fields: sfy24__Employee_Skill_Assignment__c, sfy24__Employee_Skill__c, sfy24__Employee__c
SELECT sfy24__Employee__r.Name, sfy24__Skill__r.Name, sfy24__Skill_Level__c
FROM sfy24__Employee_Skill_Assignment__c
WHERE sfy24__Skill__r.Name LIKE '%{skillName}%' AND sfy24__Skill_Level__c IN ({levels})
ORDER BY sfy24__Skill__r.Name, sfy24__Skill_Level__c DESC, sfy24__Employee__r.Name
LIMIT 200
```
**Present as:** columns Skill, Employee, Level; group by skill if several match. Count in headline.
**Notes:** levels are `Level 1` to `Level 4` (Level 4 highest). If the user gives no level, remove the `IN` line. If several skills match the pattern, list them and keep the grouping. To restrict to a team: `AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')`.

### 13. Skills required by a team and who covers them

**Ask like:** "which skills does team Assembly need" · "skill gaps in Welding" · "who in my team has the required skills"
**Inputs:** `{teamId}`
**SOQL (requirements):**
```sql
-- fields: sfy24__TeamSkill__c, sfy24__Employee_Skill__c
SELECT sfy24__EmployeeSkill__r.Name, sfy24__SkillLevel__c
FROM sfy24__TeamSkill__c
WHERE sfy24__Team__c = '{teamId}'
ORDER BY sfy24__EmployeeSkill__r.Name
```
**SOQL (what the members have):**
```sql
-- fields: sfy24__Employee_Skill_Assignment__c, sfy24__EmployeeTeam__c
SELECT sfy24__Employee__r.Name, sfy24__Skill__r.Name, sfy24__Skill_Level__c
FROM sfy24__Employee_Skill_Assignment__c
WHERE sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')
ORDER BY sfy24__Skill__r.Name, sfy24__Employee__r.Name
LIMIT 200
```
**Present as:** matrix skills (rows) by employees (columns) with levels; mark required level per skill and flag skills where nobody reaches it.
**Notes:** `SkillLevel__c` on `TeamSkill__c` is the level needed to be part of the team. Compare level strings by number (Level 3 > Level 2).

### 14. Open trainings

**Ask like:** "open trainings" · "which trainings are requested" · "ongoing trainings in team Assembly"
**Inputs:** optional `{employeeId}` or `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Employee_Training__c, sfy24__Training__c, sfy24__Employee_Skill__c
SELECT sfy24__Employee__r.Name, sfy24__Training__r.Name, sfy24__Training__r.sfy24__Employee_Skill__r.Name,
       sfy24__Training__r.sfy24__New_Level__c, sfy24__Status__c, sfy24__Date_of_Request__c, sfy24__Date_Started__c
FROM sfy24__Employee_Training__c
WHERE sfy24__Status__c IN ('Open Request', 'To Start', 'Ongoing')
ORDER BY sfy24__Status__c, sfy24__Date_of_Request__c
LIMIT 200
```
**Present as:** columns Employee, Training, Skill, Target level, Status, Requested, Started; counts per status in the headline.
**Notes:** finished outcomes are `Succeeded`, `Failed`, `Declined`. For one person add `AND sfy24__Employee__c = '{employeeId}'`; for a team add the `EmployeeTeam__c` semi-join on `sfy24__Employee__c`.

### 15. Equipment with ANDON problems

**Ask like:** "which machines are down" · "equipment with red ANDON" · "any machine needing maintenance"
**Inputs:** optional `{andonStatus}` (`Red`, `Orange`, `Blue`, `White`, `Green`)
**SOQL:**
```sql
-- fields: sfy24__Equipment__c, sfy24__TeamEquipment__c
SELECT Name, sfy24__ANDON_Status__c, sfy24__Serial_Number__c, sfy24__Product__r.Name
FROM sfy24__Equipment__c
WHERE sfy24__ANDON_Status__c = '{andonStatus}'
ORDER BY sfy24__ANDON_Status__c, Name
LIMIT 200
```
**Present as:** columns Equipment, Status (label: Red = Halted, Orange = Warning/maintenance required, Blue = Quality problem, White = Completed, Green = Running), Serial number. Count per status.
**Notes:** for "all problems" use `sfy24__ANDON_Status__c IN ('Red', 'Orange', 'Blue')`. Team's equipment: add `AND Id IN (SELECT sfy24__Equipment__c FROM sfy24__TeamEquipment__c WHERE sfy24__Team__c = '{teamId}')`. Open incidents on the machine: recipe 16.

### 16. Open incidents

**Ask like:** "open incidents" · "incidents on team Welding" · "which incidents are escalated"
**Inputs:** optional `{teamId}`, `{incidentStatus}`
**SOQL:**
```sql
-- fields: sfy24__Incident__c, sfy24__Equipment__c, sfy24__Operation__c
SELECT Name, sfy24__Subject__c, sfy24__Status__c, sfy24__Equipment__r.Name, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__ProductionOrder__r.Name, sfy24__Operation__r.sfy24__Team__r.Name, CreatedDate
FROM sfy24__Incident__c
WHERE sfy24__Status__c != 'Finished' AND sfy24__Operation__r.sfy24__Team__c = '{teamId}'
ORDER BY CreatedDate DESC
LIMIT 200
```
**Present as:** columns Incident, Subject, Status, Equipment, PO / operation, Team, Opened (days ago). Counts per status (`New`, `Ongoing`, `Escalated`).
**Notes:** the incident has no team field; team comes through the operation, so incidents on equipment only have no team. Remove the team filter for the plant. For a status use `= '{incidentStatus}'`. Remarks is long text; show only on request.

### 17. Material shortages

**Ask like:** "material shortages" · "which orders miss components" · "products with problem status for PO-0042"
**Inputs:** optional `{poName}`
**SOQL (problem status):**
```sql
-- fields: sfy24__Operation_Product__c, sfy24__ProductionOrder__c, Product2
SELECT sfy24__Production_Order__r.Name, sfy24__Production_Order__r.sfy24__Delivery_Date__c, sfy24__Operation__r.sfy24__Subject__c,
       sfy24__Product__r.Name, sfy24__Quantity__c, sfy24__Stock__c, sfy24__Status__c, sfy24__ProductAvailable__c, sfy24__Remarks__c
FROM sfy24__Operation_Product__c
WHERE sfy24__Status__c = 'Problem' AND sfy24__Production_Order__r.sfy24__ProductionOrder_Status__c != 'Done'
ORDER BY sfy24__Production_Order__r.sfy24__Delivery_Date__c
LIMIT 200
```
**SOQL (stock insufficient on open orders):**
```sql
-- fields: sfy24__Operation_Product__c, sfy24__ProductionOrder__c
SELECT sfy24__Production_Order__r.Name, sfy24__Production_Order__r.sfy24__Delivery_Date__c, sfy24__Product__r.Name,
       sfy24__Quantity__c, sfy24__Stock__c, sfy24__Status__c, sfy24__Stock_Type__c, sfy24__ProductAvailable__c
FROM sfy24__Operation_Product__c
WHERE sfy24__Stock_ok__c = FALSE AND sfy24__Status__c NOT IN ('Picked', 'Confirmed')
  AND sfy24__Production_Order__r.sfy24__ProductionOrder_Status__c != 'Done'
ORDER BY sfy24__Production_Order__r.sfy24__Delivery_Date__c
LIMIT 200
```
**Present as:** columns PO, Delivery date, Operation, Product, Required, In stock, Status, Available from. Group by PO when several lines.
**Notes:** the first query is what planners flagged; the second is calculated from stock (`Stock_ok__c` is a formula: stock greater than required). Add `AND sfy24__Production_Order__r.Name = '{poName}'` for one order. If the second query errors on the formula filter, drop it and filter client-side on `Stock < Quantity`.

### 18. Team Cockpit settings (read-only configuration view)

**Ask like:** "how is the team cockpit configured" · "which statuses does the cockpit show" · "what actions are on the cockpit buttons"
**Inputs:** optional `{settingName}`
**SOQL:**
```sql
-- fields: sfy24__TeamviewerSetting__c, sfy24__TeamviewerSettingItem__c, sfy24__TeamviewerSettingAction__c, sfy24__TeamviewerSettingFlow__c, sfy24__TeamviewerSettingHighlightRule__c
SELECT Name, sfy24__ViewType__c, sfy24__TeamReference__c, sfy24__Filter__c, sfy24__ShowWorkloadVisualisation__c,
       sfy24__ShowEmployeeColumn__c, sfy24__ShowProgressBar__c, sfy24__ShowOperationSummary__c, sfy24__External_Id__c,
       (SELECT sfy24__Status__c, sfy24__Weight__c, sfy24__VisibleLinesCount__c FROM sfy24__Teamviewer_Setting_Items__r ORDER BY sfy24__Weight__c),
       (SELECT sfy24__Label__c, sfy24__Status__c, sfy24__Flow_Name__c, sfy24__Order__c FROM sfy24__Teamviewer_Setting_Actions__r ORDER BY sfy24__Order__c),
       (SELECT sfy24__From_Status__c, sfy24__To_Status__c, sfy24__Reserve_Polca__c, sfy24__Release_Polca__c FROM sfy24__Teamviewer_Setting_Flows__r),
       (SELECT Name, sfy24__HighlightField__c, sfy24__ColorType__c, sfy24__ColorValue__c, sfy24__ApplyTo__c, sfy24__Priority__c FROM sfy24__Teamviewer_Setting_Highlight_Rules__r ORDER BY sfy24__Priority__c)
FROM sfy24__TeamviewerSetting__c
WHERE Name LIKE '%{settingName}%'
ORDER BY Name
LIMIT 20
```
**Present as:** per setting a short card: view type (Operation or Operation routing), team reference field, visible status columns in weight order with line counts, action buttons (label, shown in status, flow), status transitions (from to, reserves/releases POLCA), highlight rules (field, colour, row or cell). Explain in plain words.
**Notes:** settings are not tied to a team; a team sees the cockpit through the setting chosen on the page. `TeamReference__c` default `sfy24__From__c` means the cockpit lists routings by their From team. Filter and sort fields are JSON in long-text fields: summarise, do not dump. Only describe; configuration changes are made by an admin in Setup.

### 19. Late operations

**Ask like:** "late operations" · "which operations are past their planned end" · "overdue steps for team Assembly"
**Inputs:** optional `{teamId}`
**SOQL:**
```sql
-- fields: sfy24__Operation__c, sfy24__ProductionOrder__c
SELECT sfy24__Production_Order__r.Name, sfy24__Team__r.Name, sfy24__Sequence__c, sfy24__Subject__c, sfy24__Status__c,
       sfy24__End_Date__c, sfy24__Percentage_completion__c, sfy24__Production_Order__r.sfy24__Delivery_Date__c
FROM sfy24__Operation__c
WHERE sfy24__End_Date__c < TODAY AND sfy24__Is_Finished__c = FALSE
  AND sfy24__Status__c NOT IN ('Completed', 'Closed', 'Canceled') AND sfy24__Team__c = '{teamId}'
ORDER BY sfy24__End_Date__c
LIMIT 200
```
**Present as:** columns PO, Team, Operation, Planned end, Days late, % done, Status.
**Notes:** `End_Date__c` is the planned end (DateTime), filled by planning; operations without planned dates are not covered. Remove the team filter for the plant.

### 20. Members of a team and teams of an employee

**Ask like:** "who is in team Assembly" · "which teams is Jan Peeters in" · "members of the Welding cluster"
**Inputs:** `{teamId}` or `{employeeId}`
**SOQL (members):**
```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Employee__c, sfy24__Team__c
SELECT sfy24__Employee__r.Name, sfy24__Employee__r.sfy24__Email__c, sfy24__CapacityRenewableDaily__c, sfy24__Team__r.Name
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Team__c = '{teamId}'
ORDER BY sfy24__Employee__r.Name
LIMIT 200
```
**SOQL (teams of an employee):**
```sql
-- fields: sfy24__EmployeeTeam__c, sfy24__Team__c
SELECT sfy24__Team__r.Name, sfy24__Team__r.sfy24__Category__c, sfy24__Team__r.sfy24__Parent_Team__r.Name, sfy24__Team__r.sfy24__Team_Lead__r.Name
FROM sfy24__EmployeeTeam__c
WHERE sfy24__Employee__c = '{employeeId}'
ORDER BY sfy24__Team__r.Name
```
**Present as:** member list with daily capacity in hours (minutes / 60) and team size in the headline; or the employee's teams with category and lead.
**Notes:** `EmployeeTeam__c.CapacityRenewableDaily__c` is the capacity of the person for that team. For a Cluster, list child cells first: `SELECT Name FROM sfy24__Team__c WHERE sfy24__Parent_Team__c = '{teamId}'`.

### 21. Production orders with capacity problems

**Ask like:** "orders with capacity problems" · "which POs can't be planned" · "capacity issues"
**Inputs:** none
**SOQL:**
```sql
-- fields: sfy24__ProductionOrder__c
SELECT Name, sfy24__ProductionOrder_Status__c, sfy24__Account__r.Name, sfy24__Product__r.Name, sfy24__Delivery_Date__c, sfy24__Planned_Start__c
FROM sfy24__ProductionOrder__c
WHERE sfy24__Capacity_Problem__c = TRUE AND sfy24__ProductionOrder_Status__c != 'Done'
ORDER BY sfy24__Delivery_Date__c
LIMIT 200
```
**Present as:** columns PO, Customer, Product, Status, Planned start, Delivery date.
**Notes:** the flag is set by the planning/release logic; it is a signal, not a measurement.

### 22. Planning versions (planning optimizer)

**Ask like:** "latest planning versions" · "is the planning published" · "did the planning run fail"
**Inputs:** optional `{planningStatus}`
**SOQL:**
```sql
-- fields: sfy24__PlanningVersion__c
SELECT Name, sfy24__Status__c, sfy24__BaselineDate__c, sfy24__PlanningWindowMonths__c, sfy24__PlanningTimeUnit__c,
       sfy24__Score__c, sfy24__ErrorMessage__c, LastModifiedDate
FROM sfy24__PlanningVersion__c
ORDER BY LastModifiedDate DESC
LIMIT 20
```
**Present as:** columns Version, Status, Baseline, Window (months), Score, Last change; show the error message only for `Error`.
**Notes:** statuses flow `Draft` > `Executing` > `Transferring` > `Transferred` > `Allocating` > `Allocated` > `Publishing` > `Published`; `Archived` and `Error` are terminal. Add `WHERE sfy24__Status__c = '{planningStatus}'` to filter. Allocations per operation: `sfy24__PlanningAllocationOperation__c` (`PlannedStart__c`, `PlannedStop__c`).
