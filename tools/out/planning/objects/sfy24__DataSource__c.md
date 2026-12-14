# Datasource (sfy24__DataSource__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: ReadWrite)
- Name field: Data Source Name (Text)

## Fields (76)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AutoReschAllowPushOutView__c | Auto Resch Allow Push Out View | Checkbox | default `false`; help: This setting allows the scheduling system to automatically adjust tasks outside the currently visible planning view. When enabled, tasks can be pushed beyond t… |
| sfy24__AutoRescheduleParallelTasks__c | Auto Reschedule Parallel Tasks | Checkbox | default `false`; help: When you schedule a new event for a resource that already has existing tasks, the system should automatically adjust the timing of those tasks to accommodate t… |
| sfy24__AutoRescheduleParallelTasksMode__c | Auto Reschedule Mode | Picklist | restricted; values: `FORWARD_BACKWARD` (Forward & Backward), `FORWARD` (Forward), `BACKWARD` (Backward); help: Forward: Schedules the event to start immediately after the preceding task is completed, without modifying the dates of earlier tasks. Backward: Schedules the… |
| sfy24__Batch_class__c | Run Batch class | Text | length 255 |
| sfy24__Batch_class_name__c | Batch Class Name | Text | length 255; help: This name will appear in the planner |
| sfy24__BatchRunOnLoad__c | BatchRunOnLoad | Checkbox | default `false`; help: Run the batch class on load of the planner |
| sfy24__BatchSafetyGroupSize__c | BatchSafetyGroupSize | Number | precision 18, scale 0; default `30` |
| sfy24__Color__c | Color | Text | length 10 |
| sfy24__Color_Reference__c | Color Reference | Text | length 255; help: Reference to the colorfield |
| sfy24__CustomDataFactory__c | Custom Data Factory | Text | length 255 |
| sfy24__DefaultWorkSchedule__c | Default Work Schedule | Lookup | Lookup → sfy24__WorkSchedule__c (relationship sfy24__DefaultWorkSchedule__r; child relationship sfy24__DefaultForDataSources__r); help: The working hours of an event that has no resource. The Gantt shows and schedules such an event with this work schedule instead of treating all time as working… |
| sfy24__DeveloperName__c | Developer Name | Text | length 128; externalId; unique |
| sfy24__DisableDeleteAction__c | Hide Delete Action | Checkbox | default `false`; help: Hide the Delete event option when right-clicking an event in the scheduler. |
| sfy24__DisableEditAction__c | Hide Edit Action | Checkbox | default `false`; help: Hide the Edit event option when right-clicking an event in the scheduler. |
| sfy24__DisableScheduleValidation__c | Disable Schedule Validation | Checkbox | default `false`; help: Do not mark the events of this data source as invalid (red border) when they break a planning rule. They are still shown at their saved dates. |
| sfy24__DisableViewAction__c | Hide View Action | Checkbox | default `false`; help: Hide the View event option when right-clicking an event in the scheduler. |
| sfy24__DurationReference__c | Duration Reference | Text | length 255; help: Expressed in minutes |
| sfy24__Dynamic_Fields__c | Dynamic Fields | LongTextArea | length 131000; help: This fields saves the dynamic fields used in 24Planning |
| sfy24__EnforceBatchSafety__c | EnforceBatchSafety | Checkbox | default `true`; help: If enabled, the events will be split into groups per x (by default per 30). Per group the system will start a batch class. |
| sfy24__Event_Scheduling_Type__c | Event Scheduling Type | Picklist | restricted; values: `END_DATE` (End Date), `DURATION` (Duration); required |
| sfy24__EventDisplayNameReference__c | EventDisplayNameReference | Text | length 255 |
| sfy24__EventDraggable__c | Event Draggable | Checkbox | default `true`; help: Do you allow the events from this datasource be dragged? |
| sfy24__EventDraggableReference__c | Event Draggable Reference | Text | length 255 |
| sfy24__EventEffortReference__c | EventEffortReference | Text | length 255; help: API name of the numeric field on the event object that stores effort (in seconds). Used when capacity source is internal and the planner derives utilization fr… |
| sfy24__EventManuallyScheduled__c | Event Manually Scheduled | Checkbox | default `false`; help: If enabled, this event will remain fixed, and no automatic scheduling or dependency adjustments will be made in 24Planning. The event will not be moved by depe… |
| sfy24__EventManuallyScheduledReference__c | Event Manually Scheduled Reference | Text | length 255 |
| sfy24__EventReadOnly__c | Event Read Only | Checkbox | default `false`; help: Mark all events from this datasource to be readonly |
| sfy24__EventReadOnlyReference__c | Event Read Only Reference | Text | length 255; help: Reference to the Boolean read only field on the event object. This will override the datasource event read only setting |
| sfy24__EventResizable__c | Event Resizable | Checkbox | default `true`; help: Do you allow the events from this datasource to be resized (change duration)? |
| sfy24__EventResizableReference__c | Event Resizable Reference | Text | length 255 |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__Filter__c | Filter | Text | length 5; help: Use this field to filter/select specific events. For example : Only select work orders with status new -> Status = 'New' |
| sfy24__Filter_JSON__c | Filter JSON | LongTextArea | length 32768 |
| sfy24__HasMultipleResources__c | Has Multiple Resource | Checkbox | default `false`; help: Defines the resource discovery method. If checked, the integration uses a Junction Object to find multiple related resources. If unchecked, it expects a single… |
| sfy24__Live_Event_Type__c | Live Event Type | Picklist | restricted; values: `platform_event` (Platform Event), `push_topic` (Object Update Event); default `push_topic` |
| sfy24__LoadByDefaultFilter__c | Load By Default Filter | LongTextArea | length 32768; help: Gantt only. Only applies to projects, i.e. when this data source is a root node in the data set. Matching projects are loaded when the Gantt opens. Leave empty… |
| sfy24__ObjectToSelect__c | Event Object Name | Text | length 255; help: Select an object for the event (API name) |
| sfy24__PercentageCompletionReference__c | Percentage Completion Reference | Text | length 255; help: The Percentage Completion Reference is used to display the percentage complete of the event in the Planning view. |
| sfy24__PredecessorReference__c | PredecessorReference | Text | length 255 |
| sfy24__Resource__c | Resource | Text | length 255 |
| sfy24__Resource_Filter_JSON__c | Resource Filter JSON | LongTextArea | length 131000 |
| sfy24__ResourceAssignmentPercentageReference__c | Resource Assignment Percentage Reference | Text | length 255; help: API name of the field on the resource junction object (e.g. TaskResource__c) that stores the assignment percentage or allocation for each resource. When set, t… |
| sfy24__ResourceCapacityDateReference__c | Resource Capacity Date Reference | Text | length 255; help: API name of the Date or Datetime field on the capacity object that identifies which calendar day the capacity row applies to. |
| sfy24__ResourceCapacityFilter__c | Resource Capacity Filter | LongTextArea | length 131072; help: Optional JSON filter (same format as event and resource filters) applied when loading capacity rows from the capacity object. |
| sfy24__ResourceCapacityMaxReference__c | Resource Capacity Max Reference | Text | length 255; help: API name of the numeric field on the capacity object that stores maximum or available capacity, expressed in seconds. |
| sfy24__ResourceCapacityObjectReference__c | Resource Capacity Object Reference | Text | length 255; help: API name of the object that holds daily capacity records (used and maximum capacity per resource). Required for custom capacity source. |
| sfy24__ResourceCapacityResourceReference__c | Resource Capacity Resource Reference | Text | length 255; help: API name of the field on the capacity object that links each capacity row to a resource (lookup or text Id). |
| sfy24__ResourceCapacityUsedReference__c | Resource Capacity Used Reference | Text | length 255; help: API name of the numeric field on the capacity object that stores used or allocated capacity, expressed in seconds. |
| sfy24__ResourceDisplayNameReference__c | ResourceDisplayNameReference | Text | length 255 |
| sfy24__ResourceFilter__c | Resource Filter | LongTextArea | length 256 |
| sfy24__ResourceJunctionFromField__c | ResourceJunctionFromField | Text | length 255 |
| sfy24__ResourceJunctionName__c | ResourceJunctionName | Text | length 255 |
| sfy24__ResourceJunctionRelation__c | Resource Junction Relation | Text | length 255; help: Relation name from the event object to the resource junction object. |
| sfy24__ResourceJunctionToRelation__c | ResourceJunctionToRelation | Text | length 255 |
| sfy24__ResourceObjectName__c | Resource Object Name | Text | length 255 |
| sfy24__ResourcePlanningAvailableReference__c | Resource Planning Available Reference | Text | length 255 |
| sfy24__ResourcePlanningDefaultWorkingTime__c | Resource Planning Default Working Time | Checkbox | default `true`; help: Does the undefined time count as working or non-working? Checked: Undefined time is considered working. Unchecked: Undefined time is considered non-working. |
| sfy24__ResourcePlanningEndReference__c | Resource Planning End Reference | Text | length 255 |
| sfy24__ResourcePlanningFilter__c | Resource Planning Filter | LongTextArea | length 131072 |
| sfy24__ResourcePlanningObjectReference__c | Resource Planning Object Reference | Text | length 255 |
| sfy24__ResourcePlanningResourceReference__c | Resource Planning Resource Reference | Text | length 255 |
| sfy24__ResourcePlanningStartReference__c | Resource Planning Start Reference | Text | length 255 |
| sfy24__ResourceWorkScheduleReference__c | ResourceWorkScheduleReference | TextArea |  |
| sfy24__RuleLogic__c | RuleLogic | Text | length 255 |
| sfy24__RunBatchWithoutData__c | Run batch without data | Checkbox | default `false`; help: Run the batch class even if there is no data in the view (between the start & end date) |
| sfy24__SequenceReference__c | Sequence Reference | Text | length 255; help: Reference to the field on tasks that contains the sequence for ordering tasks in Gantt |
| sfy24__StartReference__c | StartReference | Text | length 255 |
| sfy24__StopReference__c | StopReference | Text | length 255 |
| sfy24__SuccessorReference__c | SuccessorReference | Text | length 100 |
| sfy24__TextColor_Reference__c | Text Color Reference | Text | length 255; help: Reference to the colorfield |
| sfy24__TotalDurationReference__c | Total Duration Reference | Text | length 255; help: The Total Duration value is only accurate if all interactions occur within 24Planning. If you interact with the event outside of 24Planning, the total duration… |
| sfy24__UnplannedWork__c | Unplanned Work | Checkbox | default `false`; help: If checked, the unplanned work for this datasource will be retrieved |
| sfy24__UnplannedWorkFilter__c | Unplanned Work Filter | LongTextArea | length 131072 |
| sfy24__UnplannedWorkLimit__c | Unplanned Work Limit | Number | precision 18, scale 0; required; default `1000` |
| sfy24__UnplannedWorkType__c | Unplanned Work Type | Picklist | restricted; values: `RESOURCE` (Resource), `TIME` (Time), `RESOURCE_TIME` (Resource & Time); required; help: Resource: Assign a resource to an unplanned task (dates unchanged). Note: dates are required to be displayed. Time: Schedule an unplanned task (resource unchan… |
| sfy24__Weight__c | Weight | Number | precision 18, scale 0; required; default `0`; help: The DataSources are ordered DESC in the planner based on this field. |

## Child relationships

- sfy24__DataSetDataSource__c.sfy24__DataSource__c (MD) (relationship `sfy24__Dataset_Data_Sources_del__r`)
- sfy24__DatasourceAssignmentRule__c.sfy24__Datasource__c (MD) (relationship `sfy24__DatasourceAssignmentRules__r`)
- sfy24__DataSourceDisplaySegment__c.sfy24__DataSource__c (MD) (relationship `sfy24__DataSourceDisplaySegments__r`)
- sfy24__DatasourceRelation__c.sfy24__Datasource__c (MD) (relationship `sfy24__DatasourceRelation__r`)
- sfy24__DatasourceRelation__c.sfy24__PredecessorDatasource__c (relationship `sfy24__PredecessorDatasourceRelation__r`)
- sfy24__DataSourceRule__c.sfy24__DataSource__c (relationship `sfy24__Events__r`)
- sfy24__DynamicField__c.sfy24__Datasource__c (MD) (relationship `sfy24__DynamicFields__r`)
- sfy24__X24PlanningFlowIntegrationLink__c.sfy24__Datasource__c (MD) (relationship `sfy24__FlowIntegrationLinks__r`)

## Validation rules

- Unplanned_work_duration (active): Please fill in the duration reference field when unplanned work is enabled
- Unplanned_Work_Limit (active): You cannot load more than 5000 unplanned work items

## Record types

(none)

## Field sets

(none)
