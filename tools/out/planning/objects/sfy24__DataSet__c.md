# DataSet (sfy24__DataSet__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (27)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Available_View_Presets__c | Available View Presets | MultiselectPicklist | restricted; values: `X24Planner_day` (Day), `X24Planner_week` (Week), `X24Planner_2weeks` (2 Weeks), `X24Planner_month` (Month), `X24Planner_2months` (2 Months), `X24Planner_3months` (3 Months), `X24Planner_6months` (6 Months), `X24Planner_year` (Year); default `X24Planner_month`; required; help: Defines the options available to the Planning view for displaying the planning, i.e. day, week, 2-weeks, monthly, etc. |
| sfy24__BarMargin__c | Bar Margin | Number | precision 18, scale 0; help: Space in pixels between stacked event bars in the scheduler. Recommended range: 0–20 px. Defaults to 2 if left empty. |
| sfy24__CapacityLocation__c | Capacity Location | Picklist | restricted; values: `disabled` (Disabled), `panel` (Panel), `band` (Band); default `disabled`; help: Where capacity is shown: disabled hides capacity, panel shows a separate view below the scheduler, band shows an always-visible row under each resource. |
| sfy24__CapacitySource__c | Capacity Source | Picklist | restricted; values: `internal` (Event Effort), `custom` (Custom / Related Object); default `custom`; help: Event effort uses assignment effort from the scheduler engine. Custom / Related Object uses the resource capacity mapping on the data source. |
| sfy24__CapacityVisualizationType__c | Capacity Visualisation Type | Picklist | restricted; values: `histogram` (Histogram), `utilization` (Utilisation); default `histogram`; help: Default chart type for capacity: histogram bars or utilisation percentage. |
| sfy24__EnableInfiniteScroll__c | Enable Infinite Scroll | Checkbox | default `false`; help: Enable infinite scroll for this dataset on the timeline. URL c__infiniteScroll=1 or 0 always overrides. |
| sfy24__EnableProgressiveSchedulerLoad__c | Enable Lazy Loading | Checkbox | default `false`; help: Enable lazy loading for this dataset on the timeline. URL c__progressive=1 or 0 always overrides. |
| sfy24__EndDay__c | End Day | Picklist | global value set `Weekdays`; restricted; values: `1` (Monday), `2` (Tuesday), `3` (Wednesday), `4` (Thursday), `5` (Friday), `6` (Saturday), `0` (Sunday); required; help: The last day of the week that is shown in the planner. |
| sfy24__EndHour__c | End Hour | Picklist | global value set `Hours`; restricted; values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`; required; help: The last hour of the day that is shown in the planner. |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__HideTime__c | Hide Time | Checkbox | default `false`; help: Hide the event start date and time on scheduler event bars. Leave unchecked to show the time (default). |
| sfy24__LeftPaneDefaultWidth__c | Left Pane Default Width | Number | precision 18, scale 0; help: Default width for the left sidebar when loading the page (in pixels) |
| sfy24__LoadChunkSize__c | Load Chunk Size | Number | precision 18, scale 0; required; default `500` |
| sfy24__MarkCurrentTime__c | Mark Current Time | Checkbox | default `false`; help: Show a marker on the scheduler that visualizes the current time |
| sfy24__OnlyShowOccupiedResources__c | Show Only Occupied Resources | Checkbox | default `false` |
| sfy24__ProgressiveMinimalResourceCount__c | Lazy Load Initial Resource Count | Number | precision 18, scale 0; help: First-wave resource count for lazy loading on this dataset. Leave blank to use the default (7). |
| sfy24__Public_Groups__c | Public Groups | Text | length 255; help: To control who can access this Dataset in 24Planning, list public group names, separated by semicolons. If left empty, all users will have access. |
| sfy24__RowHeight__c | Row Height | Number | precision 18, scale 0; default `50`; help: Height in pixels for scheduler resource rows when this dataset is loaded. Recommended range: 20–120 px. Defaults to 50 if left empty. |
| sfy24__Sort_Resources_by__c | (DEPRECATED) Sort Resources by | Picklist | global value set `Sort_Values`; restricted; values: `DataSourceAndAlfabet` (DataSource & Alfabet), `Alfabet`; help: This field is deprecated, use dynamic fields on datasource to filter the resource column. By default the resources are sorted by name ascending. Run the migrat… |
| sfy24__StartDay__c | Start Day | Picklist | global value set `Weekdays`; restricted; values: `1` (Monday), `2` (Tuesday), `3` (Wednesday), `4` (Thursday), `5` (Friday), `6` (Saturday), `0` (Sunday); required; help: The first day of the week that is shown in the planner. |
| sfy24__StartHour__c | Start Hour | Picklist | global value set `Hours`; restricted; values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`; required; help: The first hour of the day that is shown in the planner. |
| sfy24__TimeHighlightPreset__c | Time Highlight Preset | Lookup | Lookup → sfy24__TimeHighlightPreset__c (relationship sfy24__TimeHighlightPreset__r; child relationship sfy24__DataSets__r); help: Highlights are shown in the Planning view, e.g. you can define a highlight to show public holidays in the Planning view. |
| sfy24__UnplannedWorkLocation__c | Unplanned Work Location | Picklist | restricted; values: `right` (Right), `bottom` (Bottom); default `right`; help: Where unplanned work is shown: Right places it beside the scheduler (between the schedule and the filter bar), Bottom places it below the scheduler like the ca… |
| sfy24__UnplannedWorkSidebarOpen__c | Unplanned Work Sidebar Open | Checkbox | default `false`; help: Open the sidebar of unplanned work by default if a datasource has unplanned work enabled. |
| sfy24__View_Preset__c | Default View Preset | Picklist | restricted; values: `X24Planner_day` (Day), `X24Planner_week` (Week), `X24Planner_2weeks` (2 Weeks), `X24Planner_month` (Month), `X24Planner_2months` (2 Months), `X24Planner_3months` (3 Months), `X24Planner_6months` (6 Months), `X24Planner_year` (Year); required; help: Default time window that is shown in the planner. |
| sfy24__Weight__c | Weight | Number | precision 18, scale 0; default `0`; help: The weight determines the order in which datasets are shown in the dataset dropdown selector in the planning view. |
| sfy24__Zoom_Level__c | Zoom Level | Number | precision 3, scale 0 |

## Child relationships

- sfy24__DataSetDataSource__c.sfy24__Planning_Dataset__c (MD) (relationship `sfy24__Dataset_Data_Sources__r`)
- sfy24__PlannerFilter__c.sfy24__DataSet__c (relationship `sfy24__PlannerFilters__r`)
- sfy24__UserPlanningSettings__c.sfy24__DataSet__c (relationship `sfy24__UserPlanningSetting__r`)

## Validation rules

- RowHeight_Range (active): Row Height must be between 20 and 120 pixels.

## Record types

(none)

## Field sets

(none)
