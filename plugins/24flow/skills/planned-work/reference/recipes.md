# Planning recipes

Conventions from [shared rules](../../../shared/README.md) apply (read-only, state period, ORDER BY + LIMIT, names not Ids). Objects: see [24planning](../../../shared/products/24planning/overview.md) (domain model); describe an object in the org with the Salesforce connector's schema tool for other fields. Placeholders in `{braces}`; replace before running. Show picklist labels, not codes (view presets: see [24planning](../../../shared/products/24planning/overview.md)).

### 1. List data sets (planner views)
**Ask like:** "Which planner views exist?", "Which plannings can I choose?"
**Inputs:** none
**SOQL:**
```sql
-- fields: sfy24__DataSet__c, sfy24__DataSetDataSource__c
SELECT Name, sfy24__View_Preset__c, sfy24__Available_View_Presets__c, sfy24__StartDay__c, sfy24__EndDay__c,
       sfy24__StartHour__c, sfy24__EndHour__c, sfy24__Public_Groups__c, sfy24__Weight__c,
       (SELECT sfy24__DataSource__r.Name, sfy24__Default_Selected__c FROM sfy24__Dataset_Data_Sources__r)
FROM sfy24__DataSet__c
ORDER BY sfy24__Weight__c DESC, Name
LIMIT 200
```
**Present as:** table Data set | Default view | Hours | Visible to | Data sources (default-selected marked). Empty `Public_Groups__c` = "everyone".
**Notes:** Higher `Weight__c` is listed first in the planner dropdown (per field help: ordering of the selector). `Public_Groups__c` is enforced by the planner UI only.

### 2. Data sources of data set X
**Ask like:** "What is in the Assembly planning?", "Which layers does view X have?"
**Inputs:** `{dataSetName}`
**SOQL:**
```sql
-- fields: sfy24__DataSetDataSource__c, sfy24__DataSource__c
SELECT sfy24__Planning_Dataset__r.Name, sfy24__DataSource__r.Name, sfy24__DataSource__r.sfy24__ObjectToSelect__c,
       sfy24__DataSource__r.sfy24__ResourceObjectName__c, sfy24__DataSource__r.sfy24__Weight__c,
       sfy24__Default_Selected__c, sfy24__RootNode__c, sfy24__ShowResourceCapacity__c
FROM sfy24__DataSetDataSource__c
WHERE sfy24__Planning_Dataset__r.Name LIKE '%{dataSetName}%'
ORDER BY sfy24__Planning_Dataset__r.Name, sfy24__DataSource__r.sfy24__Weight__c DESC
LIMIT 200
```
**Present as:** table Data set | Data source | Events (object) | Resources (object) | Default | Gantt root.
**Notes:** Matches several data sets if the name is generic; group by data set. The same datasource can appear in more than one data set.

### 3. Config detail of data source X (mapping table)
**Ask like:** "How is the Assembly planning configured?", "Which fields does datasource X use?"
**Inputs:** `{dataSourceName}`
**SOQL:**
```sql
-- fields: sfy24__DataSource__c
SELECT Name, sfy24__ObjectToSelect__c, sfy24__StartReference__c, sfy24__StopReference__c, sfy24__DurationReference__c,
       sfy24__Event_Scheduling_Type__c, sfy24__EventDisplayNameReference__c, sfy24__PercentageCompletionReference__c,
       sfy24__Color_Reference__c, sfy24__TextColor_Reference__c, sfy24__PredecessorReference__c, sfy24__SuccessorReference__c,
       sfy24__ResourceObjectName__c, sfy24__ResourceDisplayNameReference__c, sfy24__Resource__c, sfy24__HasMultipleResources__c,
       sfy24__ResourceJunctionName__c, sfy24__ResourceJunctionFromField__c, sfy24__ResourceJunctionRelation__c,
       sfy24__ResourceJunctionToRelation__c, sfy24__ResourceWorkScheduleReference__c, sfy24__DefaultWorkSchedule__r.Name,
       sfy24__Filter__c, sfy24__Filter_JSON__c, sfy24__Resource_Filter_JSON__c,
       sfy24__UnplannedWork__c, sfy24__UnplannedWorkType__c, sfy24__UnplannedWorkLimit__c, sfy24__UnplannedWorkFilter__c,
       sfy24__EventReadOnly__c, sfy24__EventDraggable__c, sfy24__EventResizable__c, sfy24__CustomDataFactory__c
FROM sfy24__DataSource__c
WHERE Name LIKE '%{dataSourceName}%'
ORDER BY Name
LIMIT 20
```
**Present as:** two-column table (Setting | Value) grouped Events / Resources / Filters / Unplanned work / Behaviour; omit empty settings. Show filter rows readable ("Status equals New"), not raw JSON.
**Notes:** Meanings of every field in the [24planning](../../../shared/products/24planning/overview.md) domain model. Event scheduling type shows End Date or Duration.

### 4. Fields shown for data source X (dynamic fields)
**Ask like:** "Which fields does the planner show on events/resources?"
**Inputs:** `{dataSourceName}`
**SOQL:**
```sql
-- fields: sfy24__DynamicField__c
SELECT sfy24__Datasource__r.Name, sfy24__FieldLabel__c, sfy24__FieldReference__c, sfy24__Type__c, sfy24__Order__c,
       sfy24__Hidden__c, sfy24__Group__c, sfy24__Sorting__c
FROM sfy24__DynamicField__c
WHERE sfy24__Datasource__r.Name LIKE '%{dataSourceName}%' AND sfy24__Hidden__c = false
ORDER BY sfy24__Order__c DESC
LIMIT 200
```
**Present as:** table Label | Field | Shown on (Event, Unplanned Event, Resource, Gantt Left Pane, Event Tooltip) | Grouped.
**Notes:** Order is high to low. Empty label means the Salesforce label of the field is used. Add `AND sfy24__Type__c INCLUDES ('RESOURCE')` to see only resource-row fields.

### 5. My current planner settings
**Ask like:** "What are my planner settings?", "Which planning view do I use by default?"
**Inputs:** `{userId}` (from [identity.md](../../../shared/identity.md))
**SOQL:**
```sql
-- fields: sfy24__UserPlanningSettings__c
SELECT sfy24__Type__c, sfy24__DataSet__r.Name, sfy24__SubscribeToLive__c, sfy24__SelectedDataSources__c,
       sfy24__PinnedProjectsGantt__c, LastModifiedDate
FROM sfy24__UserPlanningSettings__c
WHERE sfy24__UserId__c = '{userId}' OR sfy24__User__c = '{userId}'
ORDER BY sfy24__Type__c
LIMIT 20
```
**Present as:** table Mode (Timeline, Gantt, Calendar) | Default data set | Live updates | Selected data sources (count) | Pinned projects (count).
**Notes:** `User__c` is a legacy text copy of the User Id; both are matched. `SelectedDataSources__c` and `PinnedProjectsGantt__c` hold Ids; resolve names with a follow-up query on `sfy24__DataSource__c` / the project object before showing. No row means the user never saved a default and the planner falls back to the first data set.

### 6. My saved filters
**Ask like:** "Which saved planner filters do I have?", "Which shared filters exist for view X?"
**Inputs:** `{userId}`, optional `{dataSetName}`
**SOQL:**
```sql
-- fields: sfy24__PlannerFilter__c
SELECT Name, sfy24__DataSet__r.Name, sfy24__Type__c, sfy24__Shared__c, sfy24__ResourceGroupField__c,
       sfy24__UnplannedGroupField__c, OwnerId, Owner.Name, LastModifiedDate
FROM sfy24__PlannerFilter__c
WHERE (OwnerId = '{userId}' OR sfy24__Shared__c = true)
  AND sfy24__DataSet__r.Name LIKE '%{dataSetName}%'
ORDER BY sfy24__DataSet__r.Name, Name
LIMIT 200
```
**Present as:** table Filter | Data set | Mode | Mine/Shared (owner name) | Grouped by.
**Notes:** Drop the dataset condition when no view is named. Filter content is JSON in `EventFilters__c`, `ResourceFilters__c`, `UnplannedFilters__c`; summarize in words only on request.

### 7. Planned events for resource or team X in a period (dynamic)
**Ask like:** "What is planned for team X next week?", "What does Y have tomorrow?"
**Inputs:** `{dataSourceName}` or event/resource object, `{resourceId}` (from [identity.md](../../../shared/identity.md)), `{periodStart}` / `{periodEnd}` (explicit boundaries, see [soql-conventions.md](../../../shared/soql-conventions.md))
**SOQL:** two steps. First read the mapping:
```sql
-- fields: sfy24__DataSource__c
SELECT Name, sfy24__ObjectToSelect__c, sfy24__StartReference__c, sfy24__StopReference__c, sfy24__DurationReference__c,
       sfy24__Event_Scheduling_Type__c, sfy24__EventDisplayNameReference__c, sfy24__Resource__c,
       sfy24__HasMultipleResources__c, sfy24__ResourceJunctionName__c, sfy24__ResourceJunctionFromField__c,
       sfy24__ResourceObjectName__c, sfy24__Filter_JSON__c
FROM sfy24__DataSource__c
WHERE sfy24__ObjectToSelect__c = '{eventObject}' OR Name LIKE '%{dataSourceName}%'
LIMIT 20
```
Then query the event object with the mapped names (single-resource template):
```sql
-- fields: sfy24__DataSource__c
SELECT Id, {title}, {start}, {stop}, {resourceField}
FROM {eventObject}
WHERE {resourceField} = '{resourceId}' AND {start} < {periodEnd} AND ({stop} > {periodStart} OR {stop} = NULL)
ORDER BY {start}
LIMIT 200
```
**Present as:** per resource and day: Day | Start | End | Event | Status. State the period and DataSource.
**Notes:** Full procedure incl. filters, junction and duration scheduling in the `planned-work` skill. Example: team operations use `sfy24__Operation__c`, `sfy24__Start_Date__c`, `sfy24__End_Date__c`, `sfy24__Team__c`; employee planning uses `sfy24__Operation_Employee__c`, `sfy24__Planned_Start_Date__c`, `sfy24__Planned_End_Date__c`, `sfy24__Employee__c`. Dynamic SOQL on arbitrary objects is only as safe as the DataSource text; if the query errors, report the misconfigured field.

### 8. Unplanned work count
**Ask like:** "How much unplanned work is there?", "How many operations still need planning?"
**Inputs:** `{dataSourceName}`
**SOQL:** first the settings:
```sql
-- fields: sfy24__DataSource__c
SELECT Name, sfy24__ObjectToSelect__c, sfy24__UnplannedWork__c, sfy24__UnplannedWorkType__c,
       sfy24__UnplannedWorkFilter__c, sfy24__UnplannedWorkLimit__c, sfy24__DurationReference__c
FROM sfy24__DataSource__c
WHERE sfy24__UnplannedWork__c = true AND Name LIKE '%{dataSourceName}%'
LIMIT 20
```
Then count on the event object with the unplanned filter translated per the Filter_JSON rules:
```sql
SELECT COUNT(Id) FROM {eventObject} WHERE {unplannedFilterConditions}
```
**Present as:** table Data source | Type (Resource, Time, Resource and Time) | Unplanned count (note if above the limit).
**Notes:** What "unplanned" means is only in `UnplannedWorkFilter__c` (typically "start is null" or "resource is null"). If that filter is empty or not translatable, say so instead of guessing. The planner loads at most `UnplannedWorkLimit__c` records (hard cap 5000).

### 9. Work schedule of employee, account or contact (lines)
**Ask like:** "What are the working hours of employee Y?", "Which work schedule does account Z use?"
**Inputs:** `{employeeName}` / `{accountName}` / `{contactName}`
**SOQL:** resolve the schedule:
```sql
-- fields: Account, Contact, sfy24__WorkSchedule__c
SELECT Name, sfy24__WorkSchedule__r.Name FROM Account WHERE Name LIKE '%{accountName}%' LIMIT 20
```
```sql
SELECT Name, sfy24__Work_Schedule__r.Name FROM Contact WHERE Name LIKE '%{contactName}%' LIMIT 20
```
For an employee (factory), go through the linked contact (employee fields: [24factory](../../../shared/products/24factory/overview.md) `sfy24__Employee__c.md`):
```sql
SELECT Name, sfy24__Contact__r.Name, sfy24__Contact__r.sfy24__Work_Schedule__r.Name
FROM sfy24__Employee__c WHERE Name LIKE '%{employeeName}%' LIMIT 20
```
Then the lines:
```sql
-- fields: sfy24__WorkScheduleLine__c
SELECT sfy24__WorkSchedule__r.Name, sfy24__IsWorking__c, sfy24__IsRecurrent__c, sfy24__RecurrentStartDay__c,
       sfy24__RecurrentEndDay__c, sfy24__StartHour__c, sfy24__EndHour__c, sfy24__StartDate__c, sfy24__EndDate__c
FROM sfy24__WorkScheduleLine__c
WHERE sfy24__WorkSchedule__r.Name = '{workScheduleName}'
ORDER BY sfy24__IsRecurrent__c DESC, sfy24__RecurrentStartDay__c, sfy24__StartDate__c
LIMIT 200
```
**Present as:** Recurring: Days | From | To | Working/Non-working. Dated: From date | To date | hours | type. Note `MarkUnspecifiedAsWorking__c` on the schedule (query it with the name).
**Notes:** The resource field that carries the schedule for a data source is `ResourceWorkScheduleReference__c`; if it names something other than these lookups, follow it. No schedule on the record: the data source `DefaultWorkSchedule__c` applies to events without resource only.

### 10. Time highlights in a period
**Ask like:** "Which public holidays are highlighted next month?", "Which days are marked in the planner?"
**Inputs:** `{dataSetName}` (optional), period literals
**SOQL:**
```sql
-- fields: sfy24__TimeHighlight__c, sfy24__TimeHighlightPreset__c, sfy24__DataSet__c
SELECT sfy24__TimeHighlightPreset__r.Name, sfy24__Start__c, sfy24__End__c
FROM sfy24__TimeHighlight__c
WHERE sfy24__Start__c <= NEXT_MONTH AND sfy24__End__c >= NEXT_MONTH
ORDER BY sfy24__Start__c
LIMIT 200
```
To restrict to one view, first get its preset: `SELECT Name, sfy24__TimeHighlightPreset__r.Name FROM sfy24__DataSet__c WHERE Name LIKE '%{dataSetName}%'`, then add `AND sfy24__TimeHighlightPreset__r.Name = '{presetName}'`.
**Present as:** table Preset | From | To.
**Notes:** The preset object has no custom fields in the generated reference; `Name` is the standard name field and is assumed. Replace `NEXT_MONTH` with the period asked and state it.

### 11. Flow rules and integrations active on data source X
**Ask like:** "Which validations run on the Assembly planning?", "Which flow buttons does datasource X have?"
**Inputs:** `{dataSourceName}`
**SOQL:** validation rules:
```sql
-- fields: sfy24__DataSourceRule__c, sfy24__Rule__c
SELECT sfy24__DataSource__r.Name, sfy24__Rule__r.Name, sfy24__Rule__r.sfy24__Flow__c,
       sfy24__Rule__r.sfy24__Flow_Namespace__c, sfy24__isExplicit__c
FROM sfy24__DataSourceRule__c
WHERE sfy24__DataSource__r.Name LIKE '%{dataSourceName}%'
ORDER BY sfy24__Rule__r.Name
LIMIT 200
```
Integrations:
```sql
-- fields: sfy24__X24PlanningFlowIntegrationLink__c, sfy24__X24PlanningFlowIntegration__c
SELECT sfy24__Datasource__r.Name, sfy24__FlowIntegration__r.Name, sfy24__FlowIntegration__r.sfy24__FlowName__c,
       sfy24__FlowIntegration__r.sfy24__Type__c, sfy24__FlowIntegration__r.sfy24__Triggers__c,
       sfy24__FlowIntegration__r.sfy24__Order__c, sfy24__IsExplicit__c
FROM sfy24__X24PlanningFlowIntegrationLink__c
WHERE sfy24__Datasource__r.Name LIKE '%{dataSourceName}%'
ORDER BY sfy24__FlowIntegration__r.sfy24__Order__c DESC
LIMIT 200
```
**Present as:** Rules: Rule | Flow | Blocking (explicit) or Warning. Integrations: Flow | Type (Action, Rule before save, Post-process, Transform) | Where triggered | Order.
**Notes:** Explicit rules cannot be overridden; non-explicit ones are warnings the planner user can ignore. Integration order is high to low.

### 12. Which data sets can a public group see
**Ask like:** "Which planner views can the Planners group see?", "Who can open view X?"
**Inputs:** `{groupName}` (public group name or developer name as the admin typed it)
**SOQL:**
```sql
-- fields: sfy24__DataSet__c
SELECT Name, sfy24__Public_Groups__c, sfy24__View_Preset__c
FROM sfy24__DataSet__c
WHERE sfy24__Public_Groups__c = null OR sfy24__Public_Groups__c LIKE '%{groupName}%'
ORDER BY Name
LIMIT 200
```
**Present as:** two lists: "Open to everyone" (empty field) and "Restricted to this group". Show the full group list of restricted views.
**Notes:** The field is free text; matching is a substring match, so confirm exact names in the output. Group membership is resolved by the planner (nested groups and roles included); to list members of a group query `Group`/`GroupMember` only if the user asks.

### 13. Which data sets or data sources use object Y
**Ask like:** "Where is Operation planned?", "Which planner shows team X's work?"
**Inputs:** `{objectApiName}`
**SOQL:**
```sql
-- fields: sfy24__DataSource__c, sfy24__DataSetDataSource__c
SELECT sfy24__DataSource__r.Name, sfy24__DataSource__r.sfy24__ObjectToSelect__c,
       sfy24__DataSource__r.sfy24__ResourceObjectName__c, sfy24__Planning_Dataset__r.Name
FROM sfy24__DataSetDataSource__c
WHERE sfy24__DataSource__r.sfy24__ObjectToSelect__c = '{objectApiName}'
   OR sfy24__DataSource__r.sfy24__ResourceObjectName__c = '{objectApiName}'
ORDER BY sfy24__Planning_Dataset__r.Name
LIMIT 200
```
**Present as:** table Object | Role (event or resource) | Data source | Data set.
**Notes:** Entry point for route 3 of the discover step. Object names are stored as text; try `sfy24__Operation__c` and `Operation__c` if nothing matches.
