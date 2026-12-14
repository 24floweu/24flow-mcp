# Datasource rule (sfy24__DataSourceRule__c)

- App: planning
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: junction table
- Name field: Name (AutoNumber, format ER-{0000000})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DataSource__c | Datasource | Lookup | Lookup → sfy24__DataSource__c (relationship sfy24__DataSource__r; child relationship sfy24__Events__r) |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Flow_Namespace__c | Flow Namespace | Formula | formula (returns Text) |
| sfy24__FlowName__c | FlowName | Formula | formula (returns Text) |
| sfy24__isExplicit__c | Is Explicit | Checkbox | default `false`; help: Enabled: the error cannot be overridden. Disbaled: the error can be considered a warning that can be overridden. In this case a Salesforce platform event will… |
| sfy24__Rule__c | Rule | Lookup | Lookup → sfy24__Rule__c (relationship sfy24__Rule__r; child relationship sfy24__Rules__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
