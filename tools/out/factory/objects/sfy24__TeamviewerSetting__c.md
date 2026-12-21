# Team Cockpit Setting (sfy24__TeamviewerSetting__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Team Cockpit Setting Name (Text)

## Fields (52)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActionAlignment__c | Action Alignment | Picklist | restricted; values: `Center`, `Left`, `Right`, `Stretch`; default `Center`; help: Select how the actions should be aligned on the Team Cockpit. |
| sfy24__ActionButtonLayout__c | Action Button Layout | Picklist | values: `Stacked`, `Wrapped`, `Inline`; default `Stacked`; help: Defines the layout of action buttons: inline, wrapped or stacked. Inline does not support action alignment. |
| sfy24__ActionButtonSize__c | Action Button Size | Picklist | values: `Medium`, `Large`, `Extra_Large` (Extra Large); default `Medium`; help: Choose the size of the action buttons. |
| sfy24__ActionViewMode__c | Action View Mode | Picklist | restricted; values: `Show All`, `Icons Only`, `Labels Only`; default `Show All`; help: Select the preferred view mode to control whether buttons should show icons, labels, or both. |
| sfy24__AllowMultipleOperationSelection__c | Allow Multiple Operation Selection | Checkbox | default `false`; help: When on, users can select multiple operations from the same status. Selection is limited to one status at a time. |
| sfy24__DisableEventListener__c | Disable Event Listener | Checkbox | default `false`; help: Avoid using platform events to refresh the team cockpit when operation routings change. |
| sfy24__EmployeeAvatarLimit__c | Employee Avatar Limit | Number | precision 3, scale 0; help: Enter the maximum number of avatars to display. The default is 3. If more employees are available than this limit, the remaining avatars will be grouped under… |
| sfy24__EmployeeAvatarSize__c | Employee Avatar Size | Picklist | global value set `Size`; restricted; values: `Small`, `Medium`, `Large`; help: Select the size of the avatars. Set to medium by default. |
| sfy24__EmployeeColorField__c | Employee Color Field | Text | length 255; help: After selecting the Employee Lookup Field, choose a field containing the color assigned to the referenced object. |
| sfy24__EmployeeImageField__c | Employee Image Field | Text | length 255; help: After selecting the Employee Lookup Field, choose a field containing a valid image URL from the referenced object. This image will be displayed as the avatar. |
| sfy24__EmployeeInitialsField__c | Employee Initials Field | Text | length 255; help: After selecting the Employee Lookup Field, choose a text field containing the initials for the referenced object. |
| sfy24__EmployeeLabelField__c | Employee Label Field | Text | length 255; help: After selecting the Employee Lookup Field, choose a text field from the referenced object that will appear as the the label in the avatar list. |
| sfy24__EmployeeReferenceField__c | Employee Reference Field | Text | length 255; help: Choose the lookup field from the previously selected Operation Employee Object that points to the employee/user. This allows the avatar list to display the cor… |
| sfy24__EventChannelConfig__c | Event Channel Config | LongTextArea | length 50000; default `"[]"` |
| sfy24__External_Id__c | Developer Name | Text | length 255; externalId |
| sfy24__Field_Set_Name__c | Field Set Name | Text | length 80 |
| sfy24__Fields_to_Search2__c | Fields to Search | LongTextArea | length 5000 |
| sfy24__Filter__c | Filter | LongTextArea | length 32768 |
| sfy24__HeaderLabelField__c | Header Label Field | Text | length 255; help: Choose a field from the Team object to display as the header label on the Team Cockpit. |
| sfy24__Operation_Field_Set__c | Operation Field Set | Text | length 80 |
| sfy24__OperationEmployeeColumnTitle__c | Operation Employee Column Title | Text | length 255; help: Defines the text shown in the column header when displaying Operation Employee. |
| sfy24__OperationEmployeeFilterInfo__c | Operation Employee Filter Info | LongTextArea | length 32768; help: Define a filter to limit which records are returned from the selected Operation Employee Object. |
| sfy24__OperationEmployeeObject__c | Operation Employee Object | Text | length 255; help: Select the object that contains references to both the operation and the employee/user. This object will be used to fetch the records that populate the avatar… |
| sfy24__OperationFields__c | Operation Fields | LongTextArea | length 5000 |
| sfy24__OperationReferenceField__c | Operation Reference Field | Text | length 255; help: Choose the lookup field from the previously selected Operation Employee Object that links each record to its corresponding operation. This ensures the avatar l… |
| sfy24__OperationRoutingFields__c | Operation Routing Fields | LongTextArea | length 5000 |
| sfy24__OperationsColumnLabelField__c | Operations Column Label Field | Text | length 255; default `"Name"`; help: The reference on the operation routing to the underlying operation(s). This will be shown as a column for each operation routing row. |
| sfy24__OperationsSummaryColumn__c | Operations Summary Column nr | Number | precision 18, scale 0; default `100`; help: Show the operations summary at column X |
| sfy24__PillSize__c | Pill Size | Picklist | values: `Medium`, `Large`, `Extra_Large` (Extra Large); default `Medium`; help: Choose the size of the pill that represent the from/to team names in the team cockpit header. |
| sfy24__ProgressColorHigh__c | Progress Color (High) | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select the progress color for High values (100% and above, including values over 100%). Uses 24Flow colors. By default Green is set. |
| sfy24__ProgressColorLow__c | Progress Color (Low) | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select the progress color for Low values (0% up to but not including 90%). Uses 24Flow colors. By default Green is set. |
| sfy24__ProgressColorMedium__c | Progress Color (Medium) | Picklist | global value set `Color`; restricted; values: `Aqua`, `Black`, `Blue`, `Brown`, `Charcoal Grey`, `Coral`, `Cyan`, `Dark Purple`, `Dusty Blue`, `Green`, `Grey`, `Light Green`, `Light Purple`, `Lime`, `Magenta`, `Navy`, `Olive`, `Orange`, `Pale Yellow`, `Peach`, `Pink`, `Purple`, `Red`, `Teal`, `White`, `Yellow`; help: Select the progress color for Medium values (90% up to but not including 100%). Uses 24Flow colors. By default Green is set. |
| sfy24__ProgressDisplayType__c | Progress Display Type (For Operations) | Picklist | values: `Bar`, `Ring`; default `Bar`; help: Choose whether progress is displayed as a line bar or a progress ring. By default Bar is set. |
| sfy24__ProgressLabelDisplay__c | Progress Label Display | Picklist | values: `ShowWithProgress` (Show with progress), `ShowOnHoverOnly` (Show on hover only); default `ShowWithProgress`; help: Show with progress: labels appear below the bar. For rings, percentages show inside and other label types below. Show on hover only: the bar or ring stays clea… |
| sfy24__ProgressLabelField__c | Progress Label Field (For Operations) | Text | length 255; help: Optional: Operation field for progress labels. By default its unset and hover shows the progress percentage. Select a field to show a custom label on the progr… |
| sfy24__ProgressPercentageField__c | Progress Percentage Field | Text | length 255; default `"sfy24__Percentage_completion__c"`; help: Select the numeric Operation field that represents progress percentage (0–100). Values are used as provided (for example, 0.5 means 0.5%). When empty or invali… |
| sfy24__ProgressRoutingDisplayType__c | Progress Display Type (Routings) | Picklist | values: `Bar`, `Ring`; default `Bar`; help: Choose whether aggregated progress is displayed as a line bar or a progress ring. By default Bar is shown. |
| sfy24__ProgressSize__c | Progress Size | Picklist | values: `Small`, `Medium`, `Large`; default `Medium`; help: Choose the size of the progress indicator (bar or ring). By default the size is Medium. |
| sfy24__RelationshipPathSingleLabelOnly__c | Relationship Path Single Label Only | Checkbox | default `false`; help: When checked, relationship path labels show only the last segment (e.g. Account Name). When unchecked, the last two segments are shown (e.g. Account › Account… |
| sfy24__SelectedOperationPillNameField__c | Selected Operation Pill Name Field | Text | length 255; default `"Name"`; help: Choose which field value will be shown inside the pill when the operation is selected. |
| sfy24__ShowActionExpander__c | Show Action Expander | Checkbox | default `true`; help: Check this to hide or show extra action buttons using the expander toggle. If disabled, all actions are always visible. |
| sfy24__ShowEmployeeColumn__c | Show Employee Column | Checkbox | default `false`; help: Check to display a column showing avatars of people currently active on the operation in Team Cockpit. |
| sfy24__ShowFromTeamsColumn__c | Show 'From Teams' Column | Checkbox | default `true`; help: When checked, Team Cockpit shows team columns per status (From/To Teams or In Teams on Expected). When unchecked, all team columns are hidden in every status. |
| sfy24__ShowLabelToggle__c | Show Label Toggle | Checkbox | default `false`; help: Shows a toggle button to expand or collapse action labels in Icons Only view mode. |
| sfy24__ShowOperationSummary__c | Show Operation Summary | Checkbox | default `true`; help: Enable this setting to show the operation summary column in the Team Cockpit. This setting is enabled by default. |
| sfy24__ShowProgressBar__c | Show Progress | Checkbox | default `false`; help: Show progress on Operation and Operation Routing rows. Configure the percentage field, display types, size, Low/Medium/High colors, and optional label field be… |
| sfy24__ShowRefreshButton__c | Show Refresh Button | Checkbox | default `false`; help: Show a refresh button on the team cockpit |
| sfy24__ShowWorkloadVisualisation__c | Show Workload Visualisation | Checkbox | default `true` |
| sfy24__SortFields__c | SortFields | LongTextArea | length 32768 |
| sfy24__SortFieldsOperation__c | SortFields | LongTextArea | length 32768 |
| sfy24__TeamReference__c | Team Reference | Text | length 255; required; default `"sfy24__From__c"` |
| sfy24__ViewType__c | View Type | Picklist | restricted; values: `OPERATION`, `OPERATION_ROUTING`; required |

## Child relationships

- sfy24__FlowIntegrationLink__c.sfy24__TeamviewerSetting__c (relationship `sfy24__TeamviewerSettingFlowIntegrationLinks__r`)
- sfy24__TeamviewerSettingAction__c.sfy24__Teamviewer_Setting__c (relationship `sfy24__Teamviewer_Setting_Actions__r`)
- sfy24__TeamviewerSettingFlow__c.sfy24__Teamviewer_Setting__c (relationship `sfy24__Teamviewer_Setting_Flows__r`)
- sfy24__TeamviewerSettingHighlightRule__c.sfy24__Teamviewer_Setting__c (relationship `sfy24__Teamviewer_Setting_Highlight_Rules__r`)
- sfy24__TeamviewerSettingItem__c.sfy24__Teamviewer_Setting__c (relationship `sfy24__Teamviewer_Setting_Items__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
