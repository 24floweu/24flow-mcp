# Checklist (sfy24__Checklist__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Checklist Name (Text)

## Fields (27)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Active__c | Active | Checkbox | default `false`; help: Marks the checklist as the active version. Only one version can be active at a time. |
| sfy24__Allow_Comment__c | Allow Comment | Checkbox | default `false`; help: Allows users to leave a general comment at the end of the checklist. |
| sfy24__Allow_Edit_Instance_Display_Name__c | Allow Edit Instance Display Name | Checkbox | default `false`; help: When enabled, users assigned the "24Checklist User - Feature Edit Instance Display Name" permission set can change the instance display name in the checklist.… |
| sfy24__Allow_Undo_Confirm__c | Allow Undo Confirm | Checkbox | default `false`; help: Allows users with the "24Checklist User - Feature Undo" permission set to undo confirmed checks. |
| sfy24__Applicable_Object__c | Applicable Object | TextArea | required; help: Salesforce Object onto which the Checklist will be shown. |
| sfy24__ChecklistRef__c | Checklist Ref | Text | length 40; required |
| sfy24__Confirmation_Mode__c | Confirmation Mode | Picklist | restricted; values: `Individual check`, `Complete checklist`; default `Individual check`; required; help: Select 'Complete' to confirm the entire checklist at once. Select 'Individual' to confirm each item separately. Note: Predecessor functionality is not supporte… |
| sfy24__Create_New_Instances__c | Create New Instances | Checkbox | default `false`; help: When enabled, users assigned the "24Checklist User - Feature Create New Instance" permission set can use "+ New" to start another run for the same record. This… |
| sfy24__Disable_Checklist_Update_Event__c | Disable Checklist Update Event | Checkbox | default `false`; help: Stops publishing the Checklist Update platform event for this checklist. Leave unchecked to keep publishing so open checklists refresh. Launch Event When still… |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Filter_Apply__c | Apply Filter | Picklist | restricted; values: `All` (All Conditions Are Met (AND)), `Any` (Any Condition Is Met (OR)), `Custom` (Custom Condition Logic Is Met); default `All`; required; help: All Conditions Are Met (AND) => Apply all checklist filter rule. Any Condition Is Met (OR) => Apply any checklist filter rule. Custom Condition Logic Is Met =>… |
| sfy24__Filter_Logic__c | Custom Filter Logic | TextArea | help: Determine when the checklist is visible by customizing the logic for the Checklist Filter Rules that you specified. For example, if you enter 1 AND (2 OR 3). |
| sfy24__Generate__c | Generate | Picklist | restricted; values: `On Load`, `When Triggered`; default `On Load`; help: Select 'On Load' to generate check results immediately, or 'When Triggered' to generate them on demand via Apex or Flow. If blank (old records), defaults to 'O… |
| sfy24__Instance_Display_Name_Field__c | Instance Display Name Field | Text | length 255; help: Pick a Checklist Result field to show as the instance title in the run menu. Leave blank for the default label (RunNumber - CreatedDate). |
| sfy24__Launch_Event_When__c | Launch Event When | Picklist | restricted; values: `Checklist Completed` |
| sfy24__Published__c | Published | Checkbox | default `false`; help: Checklist's initial status is automatically set based on the its Custom Metadata Type. The 'Publish' action button, located in the top right corner, allows use… |
| sfy24__Require_Comment__c | Require Comment | Checkbox | default `false`; help: Requires the user to provide a general comment before completing the checklist. |
| sfy24__Run_Filter_Config__c | Checklist Instance Filter Config | LongTextArea | length 32768; help: Stores a JSON filter used to filter checklist instances when multiple instances are enabled. |
| sfy24__Run_Sort_Config__c | Checklist Instance Sort Config | LongTextArea | length 32768; help: Stores a JSON array of sort fields for ordering instances when multiple instances are enabled. |
| sfy24__Show_All_Instances__c | Show All Instances | Checkbox | default `false`; help: When enabled, users can pick among all instances from the instance menu and configure how instances are filtered and sorted. |
| sfy24__Show_Confirmed_By__c | Show Confirmed By | Checkbox | default `false`; help: Default for all checks on this checklist: show the confirming user after confirmation. Per check, choose Inherit, Show, or Hide on the checklist check record. |
| sfy24__Show_Confirmed_On__c | Show Confirmed On | Checkbox | default `false`; help: Default for all checks on this checklist: show the confirmation time after confirmation. Per check, choose Inherit, Show, or Hide on the checklist check record. |
| sfy24__Show_Progress_Indicator__c | Show Progress Indicator | Checkbox | default `true` |
| sfy24__Sort_Order__c | Sort Order | Number | precision 3, scale 0; required; default `10`; help: Order of display between checklists in the page. |
| sfy24__Version__c | Version | Number | precision 18, scale 0; help: Version number of a Published Checklist. Automatically increases Version Number by one for every New Version of a Published Checklist. |
| sfy24__Version_Source__c | Version Source | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Version_Source__r; child relationship sfy24__Checklist_Versions__r); help: Identifies the original checklist from which this version was created. |
| sfy24__Version_Source_Alpha__c | Version Source Alpha | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Version_Source_Alpha__r; child relationship sfy24__Checklist_Version_Alpha__r); help: This Field holds the Checklist Id of first version created of this Checklist. |

## Child relationships

- sfy24__Checklist__c.sfy24__Version_Source__c (relationship `sfy24__Checklist_Versions__r`)
- sfy24__Checklist__c.sfy24__Version_Source_Alpha__c (relationship `sfy24__Checklist_Version_Alpha__r`)
- sfy24__Checklist_Data__c.sfy24__Checklist__c (relationship `sfy24__Checklists_Data__r`)
- sfy24__Checklist_Filter_Rule__c.sfy24__Checklist__c (relationship `sfy24__Checklist_Filter_Rules__r`)
- sfy24__ChecklistCheck__c.sfy24__Checklist2__c (relationship `sfy24__Checklist_Checks2__r`)
- sfy24__ChecklistResult__c.sfy24__Checklist__c (relationship `sfy24__ChecklistResults__r`)

## Validation rules

- Set_Filter_Logic_when_custom (active): Maintain Custom Filter Logic when Apply Filter is set to custom.

## Record types

(none)

## Field sets

(none)
