# Checklist Filter Rule (sfy24__Checklist_Filter_Rule__c)

- App: checklist
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (AutoNumber, format CFR-{0000000})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Checklist__c | Checklist | Lookup | Lookup → sfy24__Checklist__c (relationship sfy24__Checklist__r; child relationship sfy24__Checklist_Filter_Rules__r) |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Field__c | Tested Field | TextArea | help: Set the API name of the field on which the filter must apply. |
| sfy24__Input__c | Filter Value | TextArea | help: When Field, set the API name of the field for which value you want to compare. When Value, set the value for which the filter must apply. |
| sfy24__Lookup_field__c | Lookup field | Text | length 255; help: This field will have to be filled in in order to have the link between the “Related object” and the Applicable object defined on the related checklist. |
| sfy24__Operator__c | Operator | Picklist | restricted; values: `Equal To` (Equals), `Not Equal To` (Does not Equal), `Contains`, `Does not Contain`, `In`, `Not In`, `Is Null`, `Is not Null`, `Starts With`, `Greater Than`, `Less or Equal`, `Greater or Equal`; default `Equal To` |
| sfy24__Rule_Row__c | Rule Row | Number | precision 18, scale 0; help: Follow up number as used in Checklist Filter Customization. |
| sfy24__Value_Field__c | Filter Type | Picklist | restricted; values: `Value`, `Field`; help: Value : set a direct value to filter. Field : use the value set in another to filter. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
