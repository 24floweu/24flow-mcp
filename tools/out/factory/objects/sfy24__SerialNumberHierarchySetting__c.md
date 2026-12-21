# Serial Number Hierarchy Setting (sfy24__SerialNumberHierarchySetting__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Defines UI behavior for the Serial Number Hierarchy component, including units per page, structure-editing controls (drag-and-drop, up/down buttons, row actions), and whether users may change the hierarchy structure derived from the serial number profile template.
- Name field: Serial Number Hierarchy Setting Name (Text)

## Fields (11)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AllowCreatingSerialNumbers__c | Allow Creating Serial Numbers | Checkbox | default `false`; help: Check this box to create a new serial number for a code that does not exist yet. Leave unchecked to only accept existing serial numbers. |
| sfy24__AllowDragAndDrop__c | Allow Drag And Drop | Checkbox | default `true`; help: Check to allow users to drag and drop items. Uncheck to disable. |
| sfy24__AllowStructureChanges__c | Allow Structure Changes | Checkbox | default `true`; help: Check this box to allow users to modify the row structure from the template. Leave unchecked to lock the structure. |
| sfy24__AutoSave__c | Auto Save | Checkbox | default `false`; help: Check to save every change automatically. Uncheck to save with the Save button. |
| sfy24__DefaultUnitsPerPage__c | Default Units Per Page | Number | precision 18, scale 0; default `2`; help: Enter the initial number of units to show per page (use 0 for all). Users can change this in the header menu. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The unique ID used for data synchronisation. |
| sfy24__InlineRowActions__c | Inline Row Actions | Number | precision 18, scale 0; default `2`; help: Enter how many row actions appear as buttons next to each other (for example, 2). Additional actions are shown in a menu. |
| sfy24__OnlyEditCurrentOperationRows__c | Only Edit Current Operation Rows | Checkbox | default `false`; help: Check this box to restrict editing to rows of the current operation. Other rows are locked. Leave unchecked to keep all rows editable. |
| sfy24__OpenAtFirstIncompleteUnit__c | Open At First Incomplete Unit | Checkbox | default `true`; help: Check to open directly on the page with the first incomplete unit. Uncheck to always start at the first unit. |
| sfy24__ShowRowActions__c | Show Row Actions | Checkbox | default `true`; help: Check to show action options for each row. Uncheck to hide them. |
| sfy24__ShowUpAndDownButtons__c | Show Up And Down Buttons | Checkbox | default `true`; help: Check to show up and down buttons for reordering items. Uncheck to hide them. |

## Child relationships

- sfy24__FlowIntegrationLink__c.sfy24__SerialNumberHierarchySetting__c (relationship `sfy24__SNHSettingFlowIntegrationLinks__r`)
- sfy24__SerialNumberProfile__c.sfy24__SerialNumberHierarchySetting__c (relationship `sfy24__SerialNumberProfiles__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
