# Rule (sfy24__Rule__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: ReadWrite)
- Name field: Rule Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Flow__c | Flow | Text | length 250; required; help: Enter the Flow API Name. |
| sfy24__Flow_Namespace__c | Flow Namespace | Text | length 15; help: If you want to use a managed flow, enter the namespace of the flow here. |

## Child relationships

- sfy24__DataSourceRule__c.sfy24__Rule__c (relationship `sfy24__Rules__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
