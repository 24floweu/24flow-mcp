# Manual.to Mapping (sfy24__ManualTo_Mapping__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Active__c | Active | Checkbox | default `false` |
| sfy24__Code__c | Code | Text | length 255; help: Code from platform event ManualToTrigger. E.g. this can be the machine failure code that is linked with a manual to solve. |
| sfy24__Filter__c | Filter | LongTextArea | length 131072 |
| sfy24__ManualTo_Id__c | Manual.to Id | Text | length 255 |
| sfy24__ManualTo_Label__c | Manual.to Label | Text | length 255 |
| sfy24__ManualTo_Type__c | ManualTo Type | Text | length 50 |
| sfy24__Object__c | Object | Text | length 250 |
| sfy24__Show_Everywhere__c | Show Everywhere | Checkbox | default `false` |
| sfy24__Status_Code__c | OBSOLETE Status Code | MultiselectPicklist | global value set `Status_Code`; restricted; values: `500` (Default Error) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
