# 24Flow Output Tracking Setting (sfy24__X24FlowOutputTrackingSetting__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: Configure the tracking logic and display rules for the Output Tracking LWC.

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DefaultOutputType__c | Default Output Type | Picklist | restricted; values: `Output`, `Scrap`, `Rework`; default `Output`; required; help: The default output configuration applied in the absence of operator input. |
| sfy24__EnableTypeSelection__c | Enable Type Selection | Checkbox | default `false`; help: Allow the operator to select the component type (e.g., Output, Scrap or Rework). |
| sfy24__IncrementButtonSize__c | Increment Button Size | Picklist | restricted; values: `small`, `medium`, `large`; default `small`; help: The size of the buttons on the incrementer component. |
| sfy24__IncrementButtonValues__c | Increment Button Values | Text | length 32; help: Comma-separated values representing the increments and decrements for each button (e.g., 1, 5, 10). Currently up to 3 values supported. |
| sfy24__RequiredOperationStatus__c | Required Operation Status | Text | length 255; help: Allows users to specify the required operation status before an output can occur (e.g. New, In Progress, On Hold, Completed, Closed, Cannot Complete, Canceled). |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
