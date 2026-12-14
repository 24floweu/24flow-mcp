# Operation Routing Platform Event Filter (sfy24__Operation_Routing_Platform_Event_Filter__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: Set Fields and Values to configure/filter when the Platform Event 'Operation Routing Status Change' is launched.

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Condition_Operator__c | Condition Operator | Picklist | restricted; values: `Equals`, `Does Not Equal`, `Greater Than`, `Greater or Equal Than`, `Less Than`, `Less or Equal Than`, `Starts With`, `Ends With`, `Contains`, `Does Not Contains`, `Has Changed`, `Has Not Changed`, `In`, `Not In`; default `Equals`; required; help: Select the condition operator to define how the condition should be evaluated. |
| sfy24__Field_Name__c | Field Name | Text | length 255; required; help: Enter the name of the field that influences the triggering of the Platform Event. |
| sfy24__Field_Value__c | Field Value | Text | length 255; help: Enter the value that should trigger the Platform Event. Some Condition Operators do not require a value. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
