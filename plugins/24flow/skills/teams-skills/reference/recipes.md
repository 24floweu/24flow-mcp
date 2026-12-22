# Teams and skills recipes

Conventions: `{teamId}` / `{employeeId}` come from [identity.md](../../../shared/identity.md). All objects and fields carry the `sfy24__` prefix. Remove the `-- fields` comment line before running. Planning records can span several days, so periods are an overlap test (see [soql-conventions.md](../../../shared/soql-conventions.md)).

Index: 1 members of a team, teams of an employee · 2 employees with a skill · 3 skills a team needs and who covers them · 4 open trainings.

### 1. Members of a team and teams of an employee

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

### 2. Employees with a skill

**Ask like:** "who can weld" · "employees with skill TIG welding level 3 or higher" · "who has the forklift skill"
**Inputs:** `{skillName}`, optional `{levels}` e.g. `'Level 3', 'Level 4'`
**SOQL:**
```sql
-- fields: sfy24__Employee_Skill_Assignment__c, sfy24__Employee_Skill__c, sfy24__Employee__c
SELECT sfy24__Employee__r.Name, sfy24__Skill__r.Name, sfy24__Skill_Level__c
FROM sfy24__Employee_Skill_Assignment__c
WHERE sfy24__Skill__r.Name LIKE '%{skillName}%' AND sfy24__Skill_Level__c IN ({levels})
ORDER BY sfy24__Skill__r.Name, sfy24__Employee__r.Name
LIMIT 200
```
**Present as:** columns Skill, Employee, Level; people in name order, grouped by skill if several match. Count in headline. Show levels as recorded; do not rank people by level ([people.md](../../../shared/people.md)).
**Notes:** levels are `Level 1` to `Level 4` (Level 4 highest). If the user gives no level, remove the `IN` line. If several skills match the pattern, list them and keep the grouping. To restrict to a team: `AND sfy24__Employee__c IN (SELECT sfy24__Employee__c FROM sfy24__EmployeeTeam__c WHERE sfy24__Team__c = '{teamId}')`.

### 3. Skills required by a team and who covers them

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
**Present as:** matrix skills (rows) by employees (columns, in name order) with levels; mark required level per skill and flag skills where nobody reaches it. Describe gaps as training needs of the team ("Assembly L2: 1 member below the required level"), not as a judgement or ranking of people ([people.md](../../../shared/people.md)).
**Notes:** `SkillLevel__c` on `TeamSkill__c` is the level needed to be part of the team. Compare level strings by number (Level 3 > Level 2).

### 4. Open trainings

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

