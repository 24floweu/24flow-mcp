# 24Flow Component Picker Setting (sfy24__X24FlowInputTrackingSetting__mdt)

- App: factory
- Kind: Custom Metadata Type

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AutofillRemainingQuantity__c | Autofill Remaining Quantity | Checkbox | default `false`; help: Check to autofill the remaining quantity for the consumption of the selected product. |
| sfy24__DefaultInputType__c | Default Input Type | Picklist | restricted; values: `Input`, `Scrap`; default `Input`; required; help: The default input configuration applied in the absence of operator input. |
| sfy24__EnableTypeSelection__c | Enable Type Selection | Checkbox | default `false`; help: Allow the operator to select the component type (e.g., Input or Scrap). |
| sfy24__FilterAPIField__c | Filter API Field | Text | length 255; help: The api field name of the operation product that should be filtered on. |
| sfy24__FilterConditionPicklist__c | Filter Condition | Picklist | restricted; values: `Equals`, `Does not Equal`, `Greater than`, `Less than`, `Greater than or Equals`, `Less than or Equals`, `Contains`, `Does not Contain`, `In`, `Not In`, `Is null`, `Is not null`, `True`, `False`; default `Equals`; help: The specific condition used for filtering. |
| sfy24__FilterFields__c | Filter Fields | LongTextArea | length 32768; help: Enter the API names of the SObject fields you want to retrieve, separated by commas. These names form the query's SELECT list. Fields used for filtering or sor… |
| sfy24__FilterFieldValue__c | Filter Field Value | Text | length 255; help: The value that the filter should use for the corresponding api field name. If using multiple values, use a semicolon-separated list. |
| sfy24__FilterSObject__c | Filter SObject | Text | length 255; required; help: This field needs the API name of the Salesforce object that is used for the collection. |
| sfy24__FilterSortDirectionPicklist__c | Filter Sort Direction | Picklist | restricted; values: `ASC`, `DESC`; default `ASC`; help: Set sort direction: ASC (ascending) or DESC (descending). |
| sfy24__FilterSortField__c | Filter Sort Field | Text | length 255; help: This is the api name of the field used to sort on. |
| sfy24__IncrementButtonSizePicklist__c | Increment Button Size | Picklist | restricted; values: `small`, `medium`, `large`; default `small`; help: The size of the buttons on the incrementer component. |
| sfy24__IncrementButtonValues__c | Increment Button Values | Text | length 255; help: Comma-separated values representing the increments and decrements for each button (e.g., 1, 5, 10). Currently up to 3 values supported. |
| sfy24__RequiredOperationStatus__c | Required Operation Status | Text | length 255; help: Allows users to specify the required operation status before consumption can occur (e.g. New, In Progress, On Hold, Completed, Closed, Cannot Complete, Cancele… |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
