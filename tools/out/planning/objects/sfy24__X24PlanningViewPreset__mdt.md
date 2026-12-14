# 24Planning View Preset (sfy24__X24PlanningViewPreset__mdt)

- App: planning
- Kind: Custom Metadata Type

## Fields (19)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AlwaysStartFirstWeekday__c | Always Start First Weekday | Checkbox | default `false`; help: If you enable this option the view will always start on the first day of the week. If you disable this, the view will start on today. |
| sfy24__Base__c | Base | Text | length 255; required; help: The name of an existing view preset to extend |
| sfy24__CriticalPath__c | Critical Path (Gantt) | Checkbox | default `false`; help: This option, exclusive to Gantt views, lets you visualize the project's critical path. |
| sfy24__Default_Span__c | Default Span | Number | precision 18, scale 0; help: The amount of time to show by default in a view |
| sfy24__EnableColorPatterns__c | Enable Color Patterns | Checkbox | default `false`; help: Enable this option to display color patterns in the background of the events, additionally to the color of the events. |
| sfy24__EventTree__c | Event Tree (Scheduler) | Checkbox | default `false`; help: This option enables the scheduler to automatically reorder events into a tree structure based on their predecessor and hierarchy configurations. While this beh… |
| sfy24__HeaderFormat__c | Header Format | Text | length 255; help: Example: {w.}W MMM YYYY. See docs.24planning.eu for all format tokens. |
| sfy24__MainUnit__c | Main Unit | Text | length 255; required; help: Initially set to a unit. Defaults to the unit defined by the middle header. Options are: "millisecond", "second", "minute", "hour", "day", "week", "month", "qu… |
| sfy24__RowHeight__c | Row Height | Number | precision 18, scale 0 |
| sfy24__ShiftIncrement__c | Shift Increment | Number | precision 18, scale 0; required; help: The amount to shift (in shiftUnits) |
| sfy24__ShiftUnit__c | Shift Unit | Text | length 40; required; help: The unit to shift when calling next/previous to navigate in 24Planning. Valid values are "millisecond", "second", "minute", "hour", "day", "week", "month", "qu… |
| sfy24__ShowAllDependenciesOnEmptySelection__c | Show All Dependencies On Empty Selection | Checkbox | default `false`; help: This option works in conjunction with "Dependencies For Selected Events Only" to determine the behavior when no event is selected. It controls whether all depe… |
| sfy24__ShowDependenciesForSelectedEventsOnly__c | Dependencies For Selected Events Only | Checkbox | default `false`; help: By default, all dependencies are visible. Enabling this option will filter the display to show only the dependencies of the currently selected event(s). |
| sfy24__StateManager__c | State Manager (Scheduler) | Checkbox | default `false`; help: This option activates the state manager, a feature that enables undo, redo and save functionality, allowing users to save their project when it's ready. While… |
| sfy24__SubHeaderFormat__c | Sub Header Format | Text | length 255; help: Example: dd DD. See docs.24planning.eu for all format tokens. |
| sfy24__TickHeight__c | Tick Height | Number | precision 18, scale 0; required; default `50`; help: Time column height in vertical mode |
| sfy24__TickWidth__c | Tick Width | Number | precision 18, scale 0; required; default `24`; help: Time column width in horizontal mode |
| sfy24__TimeResolutionIncrement__c | Time Resolution Increment | Number | precision 18, scale 0; required; help: This value means minimal task duration you can create using UI. For example when you drag create a task or drag & drop a task, if increment is 5 and unit is 'm… |
| sfy24__TimeResolutionUnit__c | Time Resolution Unit | Text | length 40; required; help: This value means minimal task duration you can create. For example when you drag create a task or drag & drop a task, if increment is 5 and unit is 'minute' th… |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
