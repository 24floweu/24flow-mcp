# Planner Filter (sfy24__PlannerFilter__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: A saved filter of the planner: filters, sorting, grouping and panel sizes of a dataset in one mode (Timeline or Gantt), kept under a name. Public Read/Write: a planner lists it for others when it is shared. Only its owner changes, unshares or deletes it from the planner.
- Name field: Name (Text)

## Fields (17)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CapacityPanelSize__c | Capacity Panel Size | Number | precision 5, scale 0; help: Height of the capacity panel below the planner, in pixels. |
| sfy24__DataSet__c | Dataset | Lookup | Lookup → sfy24__DataSet__c (relationship sfy24__DataSet__r; child relationship sfy24__PlannerFilters__r); help: The dataset this filter belongs to. The filters of a dataset are deleted with it. |
| sfy24__EventFilters__c | Event Filters | LongTextArea | length 32768; help: The filters on the events or tasks, as JSON. |
| sfy24__EventSorters__c | Event Sorters | LongTextArea | length 32768; help: The sorting of the tasks, as JSON. |
| sfy24__LeftPaneWidth__c | Left Pane Width | Number | precision 5, scale 0; help: Width of the left pane in pixels. |
| sfy24__ResourceFilters__c | Resource Filters | LongTextArea | length 32768; help: The filters on the resources, as JSON. |
| sfy24__ResourceGroupAscending__c | Resource Group Ascending | Checkbox | default `true`; help: Resource groups in ascending order. |
| sfy24__ResourceGroupField__c | Resource Group Field | Text | length 255; help: The resource field the resources are grouped by. Empty when they are not grouped. |
| sfy24__ResourceSorters__c | Resource Sorters | LongTextArea | length 32768; help: The sorting of the resources, as JSON. |
| sfy24__Shared__c | Shared | Checkbox | default `false`; help: Listed in the planner for everyone who can see the dataset; everyone with edit rights can then change it. |
| sfy24__Type__c | Type | Picklist | restricted; values: `TIMELINE`, `GANTT`; default `TIMELINE`; required; help: The planner mode the filter is made for. |
| sfy24__UnplannedFilters__c | Unplanned Filters | LongTextArea | length 32768; help: The column filters of the unplanned work, as JSON. |
| sfy24__UnplannedGroupAscending__c | Unplanned Group Ascending | Checkbox | default `true`; help: Unplanned work groups in ascending order. |
| sfy24__UnplannedGroupField__c | Unplanned Group Field | Text | length 255; help: The field the unplanned work is grouped by. Empty when it is not grouped. |
| sfy24__UnplannedPanelHeight__c | Unplanned Panel Height | Number | precision 5, scale 0; help: Height of the unplanned work panel below the planner, in pixels. |
| sfy24__UnplannedPanelWidth__c | Unplanned Panel Width | Number | precision 5, scale 0; help: Width of the unplanned work panel beside the planner, in pixels. |
| sfy24__UnplannedSorters__c | Unplanned Sorters | LongTextArea | length 32768; help: The sorting of the unplanned work, as JSON. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
