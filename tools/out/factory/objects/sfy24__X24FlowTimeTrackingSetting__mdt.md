# 24Flow Time Tracking Setting (sfy24__X24FlowTimeTrackingSetting__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: This custom metadata type allows to configure and customize the behavior of the time tracking component and its flow.

## Fields (23)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Alignment__c | Alignment | Picklist | restricted; values: `Center`, `Left`, `Right`, `Stretch`; default `Center`; help: Select how the time activity cards should be aligned: Center (default), Left, Right, or Stretch (cards expand to fill width). Note: Stretch will only have effe… |
| sfy24__Auto_Select_Employee__c | Auto Select Employee | Checkbox | default `false`; help: When enabled, if the logged-in user has an associated employee record, it will automatically be selected. |
| sfy24__Auto_Start_Time_Entry__c | Auto Start Time Entry | Checkbox | default `false`; help: Check to automatically start the time entry when a time activity is selected. Uncheck to require users to manually press the start button after selecting an ac… |
| sfy24__Autofill_Remaining_Quantity__c | Autofill Remaining Quantity | Checkbox | default `true`; help: Check to autofill the remaining quantity for the selected operation when starting a time entry. |
| sfy24__Background_Color_Field__c | Background Color Field | Text | length 255; help: Field label on time activity that specifies the background color to be applied to the time activity. |
| sfy24__Background_Color_Section__c | Background Color Section | Text | length 255; help: Determines what section of the card will have the background color. The options are: full, top or bottom. |
| sfy24__Filter_By_Preset_Name__c | Filter By Preset Name | Text | length 255; help: To filter the shown time activities by preset, enter one of the activity preset name. |
| sfy24__Filter_By_Time_Activity_Code__c | Filter By Time Activity Code | Text | length 255; help: To filter the shown activities, enter one or more time activity codes, separated by commas. Example: TA001,TA002,TA003 |
| sfy24__Increment_Button_Size__c | Increment Button Size | Text | length 255; default `"small"`; help: Size of the increment buttons (small, medium, large). Currently supported small, medium or large. |
| sfy24__Increment_Button_Values__c | Increment Button Values | Text | length 255; default `"1"`; help: Comma-separated values representing the increments and decrements for each button (e.g., 1, 5, 10). Currently up to 3 values supported. |
| sfy24__Label_Alignment__c | Label Alignment | Text | length 255; help: Currently supports: left, middle and right. The following are also possible when no icon/image are present: top, bottom, top-left, top-right, bottom-left or bo… |
| sfy24__Label_Color_Field__c | Label Color Field | Text | length 255; help: Field label on time activity that specifies the color to be applied to the label of the time activity. |
| sfy24__Layout__c | Layout | Picklist | restricted; values: `Wrapped`, `Stacked`, `Inline`; default `Wrapped`; help: Choose how time activities are arranged: Wrapped (wrap to multiple rows), Stacked (vertical), or Inline (horizontal single row). |
| sfy24__Require_Operation_Selection__c | Require Operation Selection | Checkbox | default `false`; help: Enforce operation selection before submitting time entries. Useful for Team Cockpit. |
| sfy24__Required_Operation_Status__c | Required Operation Status | Text | length 255; help: Allows users to configure which status on operation is needed before a time entry can begin. |
| sfy24__Show_Search_Bar__c | Show Search Bar | Checkbox | default `false`; help: Determines whether to show the search bar for the time activities or not. |
| sfy24__Start_Button_Color__c | Start Button Color | Text | length 255; help: Using HSL values for colors is recommend. |
| sfy24__Start_Button_Label_Color__c | Start Button Label Color | Text | length 255; help: The label text is under custom labels for start button. |
| sfy24__Start_Button_Size__c | Start Button Size | Text | length 255; help: Currently supports small, medium or large. |
| sfy24__Stop_Button_Color__c | Stop Button Color | Text | length 255; help: Using HSL values for the color is recommend. |
| sfy24__Stop_Button_Label_Color__c | Stop Button Label Color | Text | length 255; help: The label text is found under custom labels for stop button. |
| sfy24__Stop_Button_Size__c | Stop Button Size | Text | length 255; help: Currently supports small, medium or large. |
| sfy24__Time_Activities_Card_View__c | Time Activities Card View | Checkbox | default `false`; help: Check to display time activities in a card format. Uncheck to show them in a dropdown list. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
