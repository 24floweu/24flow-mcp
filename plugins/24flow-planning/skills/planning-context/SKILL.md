---
name: planning-context
description: Explains the 24Planning (Bryntum timeline/Gantt planner, namespace sfy24) data model so planning questions can be answered from Salesforce data. Use when the user asks which planner views or data sets exist, how a planning or datasource is configured, what an admin set up for "Assembly planning", which object, resource or start/stop field a planner uses, who can see a view, or what the planner settings, work schedules or time highlights are. Covers DataSet, DataSource, DynamicField, rules, flow integrations, per-user settings and saved filters. Read first, then use planning-query to fetch the actual planned events.
---

# 24Planning context

24Planning (LWC `planner24`) is a generic planner. It owns **no business data**. Admins describe, in `sfy24__DataSource__c` records, which object holds the events and which holds the resources. The object and field names are stored **as text**, not as lookups. To read what is planned, read the configuration first, then query the mapped objects (see `planning-query`).

Conventions (read-only, namespaced names, date literals, LIMIT/ORDER BY, names not Ids, markdown tables) are in `24flow-context`. Resolving "me", "user X" or "team X" to Ids is `24flow-identity`.

## Model

```
DataSet (a planner view)
  └─ DataSetDataSource (junction; Planning_Dataset__c → DataSet, DataSource__c → DataSource)
       └─ DataSource (what to show: event object + resource object + field mapping)
            ├─ DynamicField          fields shown on events/resources/tooltips
            ├─ DatasourceRelation    hierarchy / dependency (predecessor) links
            ├─ DatasourceAssignmentRule  event field vs resource field matching
            ├─ DataSourceRule → Rule  validation flows
            └─ X24PlanningFlowIntegrationLink → X24PlanningFlowIntegration  action flows
```

- A **DataSet** = one planner view a user can pick: default view preset, allowed presets, visible hours/days, capacity and unplanned-work layout, `Public_Groups__c` (semicolon-separated public group names; empty = everyone).
- A **DataSource** = one layer in that view. A view normally combines several (for example operations on teams plus time off).
- `DataSetDataSource__c` has two master-detail fields: `sfy24__Planning_Dataset__c` (to DataSet) and `sfy24__DataSource__c` (to DataSource). It also carries `Default_Selected__c`, `RootNode__c` (Gantt project level) and `ShowResourceCapacity__c`.
- A DataSource can be in several DataSets.

## Text-based mapping (the key idea)

DataSource fields such as `ObjectToSelect__c`, `ResourceObjectName__c`, `StartReference__c`, `StopReference__c`, `Resource__c` hold API names as strings. They are not relationships, so you cannot traverse them in SOQL. Read them, then build SOQL on the named object. Names normally already include the namespace (for 24Factory objects `sfy24__Operation__c`). If a name is not found, retry with and without the `sfy24__` prefix.

Mapping field details: `references/domain-model.md`.

## Per-user and supporting data

- `sfy24__UserPlanningSettings__c`: per user and mode (`TIMELINE`, `GANTT`, `CALENDAR`), the default (pinned) DataSet, selected datasources, pinned Gantt projects. User link: `UserId__c` (lookup) or legacy text `User__c`.
- `sfy24__PlannerFilter__c`: saved filters (owner = `OwnerId`), per DataSet and mode; `Shared__c` shows it to everyone who sees the DataSet.
- `sfy24__WorkSchedule__c` and `WorkScheduleLine__c`: working hours. Linked from `Account.sfy24__WorkSchedule__c`, `Contact.sfy24__Work_Schedule__c` and `DataSource.DefaultWorkSchedule__c`.
- `sfy24__TimeHighlightPreset__c` and `TimeHighlight__c`: highlighted periods (public holidays), linked from `DataSet.TimeHighlightPreset__c`.
- `sfy24__ResourceCapacity__c` and `ResourceAvailability__c`: demo capacity and availability rows on Account. Real capacity objects are named on the DataSource (`ResourceCapacityObjectReference__c`).
- `X24PlanningViewPreset__mdt`: zoom presets (custom metadata; not queryable through every read-only connector).

## View presets

`View_Preset__c` (default) and `Available_View_Presets__c` use: `X24Planner_day`, `X24Planner_week`, `X24Planner_2weeks`, `X24Planner_month`, `X24Planner_2months`, `X24Planner_3months`, `X24Planner_6months`, `X24Planner_year`. Show the label (Day, Week, 2 Weeks, Month, 2 Months, 3 Months, 6 Months, Year), not the code.

## Typical 24Flow setup

Datasources usually point at 24Factory objects (see `factory-context`):

| Pattern | Event object | Resource object |
|---|---|---|
| Operations per team | `sfy24__Operation__c` (`Start_Date__c`, `End_Date__c`) | `sfy24__Team__c` via `Operation__c.Team__c` |
| Operations per employee | `sfy24__Operation_Employee__c` (`Planned_Start_Date__c`, `Planned_End_Date__c`) | `sfy24__Employee__c` via `Employee__c` |

Any other object is possible. Never assume; read the DataSource.

## Which skill answers what

| Question | Skill |
|---|---|
| Which views/datasets exist, who sees them, how is X configured, my settings, saved filters, work schedules, highlights, rules | `planning-query` recipes (configuration) |
| What is planned for team/employee/resource X in a period; unplanned work | `planning-query` (discover then query) |
| Who is "me" / "team X" | `24flow-identity` |
| Factory object fields (Operation, Team, Employee) | `factory-context` |

## References

- [references/object-catalog.md](references/object-catalog.md): all objects, one line each. For other fields describe the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`).
- [references/domain-model.md](references/domain-model.md): relationship map, key fields with types and picklist values, DataSource mapping fields.

Sharing note: with read-only access, a user only sees what sharing allows. `DataSet.Public_Groups__c` is enforced by the planner UI, not by SOQL; state it when relevant.
