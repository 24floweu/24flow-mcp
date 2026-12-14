# Datasource Assignment Rule (sfy24__DatasourceAssignmentRule__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Datasource Assignment Rule Name (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Datasource__c | Datasource | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__Datasource__r; child relationship sfy24__DatasourceAssignmentRules__r) |
| sfy24__EventField__c | Event Field | Lookup | Lookup → sfy24__DynamicField__c (relationship sfy24__EventField__r; child relationship sfy24__DatasourceAssignmentEventField__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operator__c | Operator | Picklist | restricted; values: `CONTAINS_ALL` (Contains All), `CONTAINS_ANY` (Contains Any), `CONTAINS_NONE` (Contains None), `EQUALS` (Equals), `DOES_NOT_EQUAL` (Does Not Equal), `GREATER_THAN` (Greater Than), `LESS_THAN` (Less Than), `GREATER_THAN_OR_EQUALS` (Greater Than or Equals), `LESS_THAN_OR_EQUALS` (Less Than or Equals), `IS_NULL` (Is Null), `IS_NOT_NULL` (Is Not Null), `IS_TRUE` (Is True), `IS_FALSE` (Is False); required |
| sfy24__ResourceField__c | Resource Field | Lookup | Lookup → sfy24__DynamicField__c (relationship sfy24__ResourceField__r; child relationship sfy24__DatasourceAssignmentResourceField__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
