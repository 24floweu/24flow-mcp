# Check (sfy24__Check__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (34)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Additional_Documentation__c | Additional Documentation | Html | length 5000 |
| sfy24__AllowComment__c | Allow Comment | Checkbox | default `false`; help: Allows users to leave comments on checks |
| sfy24__Applicable_Field__c | Applicable Field | TextArea | help: Only use in case Type is set to Update Field or Update related list. Set the API name of the field that must be updated with the input value given by the user.… |
| sfy24__Applicable_Object__c | Applicable Object | TextArea | help: Set the API name of the object in case the check can only be applied on this object. Also this is a pre-requisite to use the Update Field functionality (in con… |
| sfy24__BehaviorTresholdTimer__c | Threshold Timer Input Behavior | Picklist | restricted; values: `DisableInputExceeded`, `EnableInputExceeded`; help: EnableInputExceeded: user can complete the check after timer expired. DisableInputExceeded: user cannot complete the check after timer expired. |
| sfy24__Checkbox_Input_Display_Size__c | Checkbox input display size | Picklist | restricted; values: `Small`, `Medium`, `Large`; default `Medium`; help: Large: prominent buttons (e.g. manufacturing). Medium: standard checkbox button. Small: smallest checkbox button for dense layouts (e.g. quotes). |
| sfy24__CheckboxDefaultValue__c | Checkbox Default Value | Checkbox | default `false`; help: Based on the value of this field, the check will show a checked or unchecked checkbox as default value in a checklist. In the checklist, this default value can… |
| sfy24__Confirmed_By_Display__c | Show Confirmed By | Picklist | global value set `Confirmation_Metadata_Display`; restricted; values: `Inherit` (Inherit from checklist), `Show`, `Hide`; help: When this check is added to a checklist, new checklist checks start with this value unless you set it explicitly on the checklist check. Inherit follows the ch… |
| sfy24__Confirmed_On_Display__c | Show Confirmed On | Picklist | global value set `Confirmation_Metadata_Display`; restricted; values: `Inherit` (Inherit from checklist), `Show`, `Hide`; help: When this check is added to a checklist, new checklist checks start with this value unless you set it explicitly on the checklist check. Inherit follows the ch… |
| sfy24__Default_Value_Checkbox__c | Default Value Checkbox | Picklist | restricted; values: `NONE`, `Not Ok`, `Ok`; default `NONE`; help: Checkbox values of the visual picker |
| sfy24__Description__c | Description | Html | length 5000 |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Free_Input_Template__c | Input Placeholder | LongTextArea | length 32768; help: Enter a value to use as placeholder in the input field. Only relevant for input types “Input Field”, “Rich Text” and “Numeric" |
| sfy24__Free_Input_Type__c | Input Type | Picklist | restricted; values: `Boolean` (Checkbox), `Input Field` (Text), `Rich Text`, `Select List` (Picklist), `Numeric`, `Date`, `Date/Time` |
| sfy24__Generate_x_times__c | Generate x times | Number | precision 2, scale 0; default `1`; help: Generate X times per checklist. |
| sfy24__HelpText__c | Help Text | TextArea | help: If the input type is “Input Field” or “Rich Text”, we recommend to use field Input Placeholder. |
| sfy24__InputRequired__c | Input Required | Checkbox | default `false`; help: If enabled, the user is obligated to fill in the check before he can confirm. |
| sfy24__Launch_Event_When__c | Launch Event When | Picklist | restricted; values: `Check Generated`, `Check Confirmed`; help: Launch a Salesforce platform event when this check is generated or when this check has been confirmed. |
| sfy24__LaunchTimer__c | Launch Timer | Picklist | restricted; values: `Immediately`, `PredecessorConfirmation` (After Predecessor confirmation); help: Indicate when the the timer must start counting. Immediately: Upon first checklist generation or After Predecessor confirmation. |
| sfy24__NumericInputDecimals__c | Decimals | Number | precision 2, scale 0; default `0`; help: The amount of decimals you wish to use for this field |
| sfy24__PicklistValues__c | Picklist Values | TextArea | help: Set Picklist values. The check will show a picklist with the values provided in this field. Each value should be on its own line. |
| sfy24__Published__c | Published | Formula | formula (returns Checkbox); help: This checkbox gets checked whenever the checklist of this check is published. |
| sfy24__Published_Status__c | Published Status | Picklist | values: `Published`, `Draft`; help: Automatically defines whether a check is published, draft or none (last is possible when version management is off). |
| sfy24__Published_Value__c | Published Value | Formula | formula (returns Text); help: Value of the Published Status field used for search layouts. |
| sfy24__Range_From__c | From | Number | precision 18, scale 2; help: If the input falls outside the defined range, a Salesforce platform event is generated. In order to use the Range functionality, the Input Type must be set to… |
| sfy24__Range_To__c | To | Number | precision 18, scale 2 |
| sfy24__RequireComment__c | Require Comment | Checkbox | default `false`; help: Requires the user to provide a comment when submitting a check |
| sfy24__Show_Timer__c | Show Timer | Checkbox | default `false`; help: Choose to show a timer on the check. Will turn red in case there is a Timer Threshold set. |
| sfy24__TimebreachEvent__c | Launch Threshold Breach Event | Checkbox | default `false`; help: Launch a Salesforce platform event when the Timer Threshold has been exceeded. |
| sfy24__Timer_Type__c | Timer Type | Picklist | restricted; values: `Countdown` (Count Down), `Count Up`; help: Must be set for the timer to work. |
| sfy24__TimerCompleteMessage__c | Timer Complete Message | Text | length 20; default `"Complete"`; help: Message to display in the doughnut chart when the timer is complete |
| sfy24__Treshold_Timer__c | Threshold Timer | Number | precision 4, scale 0; help: At least within each n minutes a value must be given. The timer will become red if not and the exceeding of the threshold is registered. You can also choose to… |
| sfy24__Type__c | Type | Picklist | restricted; values: `Free Input`, `Update Field`, `Update Related List Records`; required; help: Free input : Select an input type for which the entered values are stored in a check record. Update field : Set a field of an object's record in which the valu… |
| sfy24__Upload_File__c | Upload File | Checkbox | default `false`; help: If this checkbox is enabled, the user can attach a file to the check. File size cannot exceed 2GB. |

## Child relationships

- sfy24__Check_Escalation_Value__c.sfy24__Check__c (relationship `sfy24__Check_Escalation_Values__r`)
- sfy24__Checklist_Data__c.sfy24__Check__c (relationship `sfy24__Checklists_Data__r`)
- sfy24__ChecklistCheck__c.sfy24__Check2__c (relationship `sfy24__Checklist_Checks2__r`)
- sfy24__CheckResult__c.sfy24__Check__c (MD) (relationship `sfy24__CheckResults__r`)

## Validation rules

- Applicable_Field_required (active): Applicable Field is required.
- Applicable_Object_Required (active): Applicable Object is required.
- Checklist_default_value_not_available (active): This field is not available for this input type
- Decimals_Required_Numeric_Input (active): Decimals are required when using Numeric input
- Free_Input_Template_Validation (inactive): Complete this field.
- Launch_Timer_Validation (active): Complete this field.
- Picklist_Value_Check (active): Field “Picklist values” should be filled in.
- Picklist_Value_Not_Available (active): Picklist values are not available for this type
- Placeholder_Not_Available_For_Type (active): Placeholders are not available for this field type
- Range_Validation (active): Range fields can only be used for the numeric input type.
- Threshold_Timer_Behavior_Validation (active): Complete this field.

## Record types

(none)

## Field sets

(none)
