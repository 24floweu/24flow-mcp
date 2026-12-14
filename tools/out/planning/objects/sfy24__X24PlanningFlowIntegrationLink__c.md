# Flow Integration Link (sfy24__X24PlanningFlowIntegrationLink__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Flow Integration Link Name (AutoNumber, format FIL-{00000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Datasource__c | Datasource | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__Datasource__r; child relationship sfy24__FlowIntegrationLinks__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FlowIntegration__c | Flow Integration | MasterDetail | MD → sfy24__X24PlanningFlowIntegration__c (relationship sfy24__FlowIntegration__r; child relationship sfy24__FlowIntegrationLinks__r) |
| sfy24__IsExplicit__c | Is Explicit | Checkbox | default `false` |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
