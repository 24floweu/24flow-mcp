# 24Planning domain model

Meaning, relations and key fields (API | type | meaning). Full object list: [object-catalog.md](object-catalog.md). For fields not listed, describe the object in the org with the Salesforce connector's schema tool (e.g. `getObjectSchema`).

## Relationship map

| Parent | Child | Field (API) | Type |
|---|---|---|---|
| `sfy24__DataSet__c` | `sfy24__DataSetDataSource__c` | `sfy24__Planning_Dataset__c` | master-detail (rel. `sfy24__Dataset_Data_Sources__r`) |
| `sfy24__DataSource__c` | `sfy24__DataSetDataSource__c` | `sfy24__DataSource__c` | master-detail (rel. `sfy24__DataSource__r`, child rel. `sfy24__Dataset_Data_Sources_del__r`) |
| `sfy24__DataSource__c` | `sfy24__DynamicField__c` | `sfy24__Datasource__c` | master-detail (child rel. `sfy24__DynamicFields__r`) |
| `sfy24__DataSource__c` | `sfy24__DatasourceRelation__c` | `sfy24__Datasource__c` | master-detail; also lookup `sfy24__PredecessorDatasource__c` |
| `sfy24__DataSource__c` | `sfy24__DatasourceAssignmentRule__c` | `sfy24__Datasource__c` | master-detail; lookups `EventField__c`, `ResourceField__c` to DynamicField |
| `sfy24__DataSource__c` | `sfy24__DataSourceDisplaySegment__c` | `sfy24__DataSource__c` | master-detail |
| `sfy24__DataSource__c` | `sfy24__DataSourceRule__c` | `sfy24__DataSource__c` | lookup; `sfy24__Rule__c` lookup to `sfy24__Rule__c` |
| `sfy24__DataSource__c` | `sfy24__X24PlanningFlowIntegrationLink__c` | `sfy24__Datasource__c` | master-detail; `sfy24__FlowIntegration__c` master-detail to `sfy24__X24PlanningFlowIntegration__c` |
| `sfy24__DataSet__c` | `sfy24__UserPlanningSettings__c` | `sfy24__DataSet__c` | lookup |
| `sfy24__DataSet__c` | `sfy24__PlannerFilter__c` | `sfy24__DataSet__c` | lookup |
| `sfy24__DataSet__c` | `sfy24__TimeHighlightPreset__c` | `sfy24__TimeHighlightPreset__c` (on DataSet) | lookup; `TimeHighlight__c` is master-detail child of the preset |
| `sfy24__WorkSchedule__c` | `sfy24__WorkScheduleLine__c` | `sfy24__WorkSchedule__c` | master-detail |
| `sfy24__WorkSchedule__c` | Account / Contact / DataSource | `Account.sfy24__WorkSchedule__c`, `Contact.sfy24__Work_Schedule__c`, `DataSource.sfy24__DefaultWorkSchedule__c` | lookup |
| User | `sfy24__UserPlanningSettings__c` | `sfy24__UserId__c` | lookup (also text `sfy24__User__c`) |

`sfy24__DataSetDataSource__c` therefore reaches the DataSource through `sfy24__DataSource__c` (relationship `sfy24__DataSource__r`) and the DataSet through `sfy24__Planning_Dataset__c` (relationship `sfy24__Planning_Dataset__r`). Use `sfy24__DataSource__r.Name` and `sfy24__Planning_Dataset__r.Name` in SOQL.

## DataSet fields

| API | Type | Meaning |
|---|---|---|
| `Name` | Text | View name |
| `sfy24__View_Preset__c` | Picklist | Default time window (picklist code, see SKILL.md) |
| `sfy24__Available_View_Presets__c` | Multi-picklist | Multi-select of allowed windows |
| `sfy24__StartDay__c` / `EndDay__c` | Picklist | First/last weekday shown (`1` Monday to `6` Saturday, `0` Sunday) |
| `sfy24__StartHour__c` / `EndHour__c` | Picklist | First/last hour shown (0 to 23) |
| `sfy24__Public_Groups__c` | Text | Allowed public groups, `;` separated; empty = all users |
| `sfy24__Weight__c` | Number | Order in the dataset dropdown |
| `sfy24__CapacityLocation__c` | Picklist | `disabled`, `panel`, `band` |
| `sfy24__CapacitySource__c` | Picklist | `internal` (event effort) or `custom` (capacity object on the DataSource) |
| `sfy24__CapacityVisualizationType__c` | Picklist | `histogram` or `utilization` |
| `sfy24__UnplannedWorkLocation__c` | Picklist | `right` or `bottom` |
| `sfy24__OnlyShowOccupiedResources__c` | Checkbox | Hide resources without events |
| `sfy24__TimeHighlightPreset__c` | Lookup | Highlight preset (holidays) |

## DataSource mapping fields (all text unless noted)

Events

| API | Type | Meaning |
|---|---|---|
| `Name` | Text | Datasource name |
| `sfy24__ObjectToSelect__c` | Text | API name of the event object |
| `sfy24__StartReference__c` | Text | Event field holding the start (Date/DateTime) |
| `sfy24__StopReference__c` | Text | Event field holding the end (used when `Event_Scheduling_Type__c` = `END_DATE`) |
| `sfy24__DurationReference__c` | Text | Event field with the duration in minutes (used when scheduling type = `DURATION`; also needed for unplanned work) |
| `sfy24__Event_Scheduling_Type__c` | Picklist | `END_DATE` or `DURATION` |
| `sfy24__EventDisplayNameReference__c` | Text | Event field shown as the bar title |
| `sfy24__PercentageCompletionReference__c` | Text | Event field with percent complete |
| `sfy24__Color_Reference__c` / `TextColor_Reference__c` | Text | Event fields with bar and text color |
| `sfy24__PredecessorReference__c` / `SuccessorReference__c` | Text | Dependency fields |
| `sfy24__Filter__c` | Text | Legacy short filter (5 chars max per generated schema) |
| `sfy24__Filter_JSON__c` | LongText | Event filter (JSON, see planning-query) |
| `sfy24__LoadByDefaultFilter__c` | LongText | Gantt only: projects loaded on open |
| `sfy24__EventReadOnly__c`, `EventDraggable__c`, `EventResizable__c` | Checkbox | Edit behavior flags |

Resources

| API | Type | Meaning |
|---|---|---|
| `sfy24__ResourceObjectName__c` | Text | API name of the resource object |
| `sfy24__ResourceDisplayNameReference__c` | Text | Resource field shown as the row title |
| `sfy24__Resource__c` | Text | **Single resource** (`HasMultipleResources__c` = false): lookup field on the event object pointing to the resource. **Multiple resources**: field on the junction object pointing to the resource |
| `sfy24__HasMultipleResources__c` | Checkbox | false: one resource per event. true: events reach resources through a junction object |
| `sfy24__ResourceJunctionName__c` | Text | Junction object API name (multiple resources) |
| `sfy24__ResourceJunctionFromField__c` | Text | Junction field pointing to the event |
| `sfy24__ResourceJunctionRelation__c` | Text | Child relationship name from event to junction |
| `sfy24__ResourceJunctionToRelation__c` | Text | Relationship name from junction to resource |
| `sfy24__ResourceFilter__c`, `Resource_Filter_JSON__c` | LongText | Resource filter |
| `sfy24__ResourceWorkScheduleReference__c` | Text | Resource field(s) pointing to a work schedule |
| `sfy24__DefaultWorkSchedule__c` | Lookup (rel `sfy24__DefaultWorkSchedule__r`) | Working hours of events without resource |

Unplanned work: `UnplannedWork__c` (enabled), `UnplannedWorkFilter__c` (JSON filter), `UnplannedWorkType__c` (`RESOURCE`, `TIME`, `RESOURCE_TIME`), `UnplannedWorkLimit__c`.

Capacity (custom source): `ResourceCapacityObjectReference__c`, `ResourceCapacityResourceReference__c`, `ResourceCapacityDateReference__c`, `ResourceCapacityMaxReference__c`, `ResourceCapacityUsedReference__c` (both in seconds), `ResourceCapacityFilter__c`. `EventEffortReference__c` for internal source (seconds).

Resource availability: `ResourcePlanningObjectReference__c`, `ResourcePlanningResourceReference__c`, `ResourcePlanningStartReference__c`, `ResourcePlanningEndReference__c`, `ResourcePlanningAvailableReference__c`, `ResourcePlanningFilter__c`, `ResourcePlanningDefaultWorkingTime__c`.

Other: `Weight__c` (order, descending), `CustomDataFactory__c` (Apex class that supplies data; then the text mapping may be empty and the planned data cannot be queried generically; say so), `Batch_class__c`, `Dynamic_Fields__c` (legacy cache of fields).

## DynamicField

Fields shown per datasource: `FieldReference__c` (API name), `FieldLabel__c`, `Type__c` (multi-select `EVENT`, `UNPLANNED-EVENT`, `RESOURCE`, `GANTT-LEFT-PANE`, `EVENT_TOOLTIP`), `Order__c` (high to low), `Hidden__c`, `Group__c`, `Sorting__c`, `Filter__c`. `RelatedObject__c`/`FieldObjectType__c` describe lookups. Use `Type__c INCLUDES ('RESOURCE')` to find resource-row fields.

## Rules and flows

- `DataSourceRule__c` links a DataSource to a `Rule__c` (`Flow__c`, `Flow_Namespace__c`); `isExplicit__c` true = violation blocks, false = overridable warning.
- `X24PlanningFlowIntegration__c`: `FlowName__c`, `Type__c` (`ACTION`, `RULE`, `POST-PROCESS`, `TRANSFORM`), `Triggers__c` (multi: `EVENT`, `EVENT_MENU`, `UNPLANNED_EVENT_MENU`, `UNPLANNED_TOOLBAR`, `TOP_TOOLBAR`, `BOTTOM_TOOLBAR`, `GANTT_LEFT_PANE`), `Order__c`. Linked per DataSource by `X24PlanningFlowIntegrationLink__c`.

## Work schedules

`WorkScheduleLine__c`: either recurrent (`IsRecurrent__c` true, `RecurrentStartDay__c`/`RecurrentEndDay__c` as `Monday`..`Sunday`, `weekday`, `weekend`) or dated (`StartDate__c`/`EndDate__c`); `StartHour__c`/`EndHour__c` are Time; `IsWorking__c` false = non-working (holiday, time off). `WorkSchedule__c.MarkUnspecifiedAsWorking__c` says whether uncovered time counts as working.

## Other key fields

| Object.field | Type | Meaning |
|---|---|---|
| `sfy24__UserPlanningSettings__c.sfy24__Type__c` | Picklist | `GANTT`, `TIMELINE`, `CALENDAR` |
| `sfy24__UserPlanningSettings__c.sfy24__UserId__c` → User (rel `sfy24__UserId__r`) | Lookup | owner (legacy text `sfy24__User__c`) |
| `sfy24__UserPlanningSettings__c.sfy24__DataSet__c` → DataSet (rel `sfy24__DataSet__r`) | Lookup | pinned default view |
| `sfy24__UserPlanningSettings__c.sfy24__SelectedDataSources__c`, `PinnedProjectsGantt__c` | LongText | JSON selections |
| `sfy24__PlannerFilter__c.sfy24__Type__c` | Picklist | `TIMELINE`, `GANTT` |
| `sfy24__PlannerFilter__c.sfy24__DataSet__c` → DataSet (rel `sfy24__DataSet__r`) | Lookup | view the filter belongs to |
| `sfy24__PlannerFilter__c.sfy24__Shared__c` | Checkbox | visible to all who see the DataSet |
| `sfy24__PlannerFilter__c.sfy24__EventFilters__c`, `ResourceFilters__c`, `UnplannedFilters__c` | LongText | JSON filters |
| `sfy24__DatasourceRelation__c.sfy24__Type__c` | Picklist | `Hierarchy`, `Dependency` |
| `sfy24__DatasourceRelation__c.sfy24__PredecessorDatasource__c` → DataSource (rel `sfy24__PredecessorDatasource__r`) | Lookup | required |
| `sfy24__DatasourceAssignmentRule__c.sfy24__Operator__c` | Picklist | `CONTAINS_ALL`, `CONTAINS_ANY`, `CONTAINS_NONE`, `EQUALS`, `DOES_NOT_EQUAL`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUALS`, `LESS_THAN_OR_EQUALS`, `IS_NULL`, `IS_NOT_NULL`, `IS_TRUE`, `IS_FALSE` |
| `sfy24__DatasourceAssignmentRule__c.sfy24__EventField__c`, `ResourceField__c` → DynamicField (rel `sfy24__EventField__r`, `sfy24__ResourceField__r`) | Lookup | matched fields |
| `sfy24__DataSourceRule__c.sfy24__Rule__c` → Rule (rel `sfy24__Rule__r`), `sfy24__DataSource__c` (rel `sfy24__DataSource__r`) | Lookup | rule link |
| `sfy24__Rule__c.sfy24__Flow__c`, `Flow_Namespace__c` | Text | flow API name and namespace |
| `sfy24__X24PlanningFlowIntegrationLink__c.sfy24__Datasource__c`, `sfy24__FlowIntegration__c` | Master-detail | DataSource (rel `sfy24__Datasource__r`), integration (rel `sfy24__FlowIntegration__r`) |
| `sfy24__WorkScheduleLine__c.sfy24__WorkSchedule__c` → WorkSchedule (rel `sfy24__WorkSchedule__r`) | Master-detail | parent |
| `sfy24__WorkScheduleLine__c.sfy24__StartHour__c`, `EndHour__c` | Time | daily window |
| `sfy24__TimeHighlight__c.sfy24__Start__c`, `End__c` | DateTime | highlighted period (required) |
| `sfy24__TimeHighlight__c.sfy24__TimeHighlightPreset__c` (rel `sfy24__TimeHighlightPreset__r`, child `sfy24__TimeHighlights__r`) | Master-detail | parent preset |
