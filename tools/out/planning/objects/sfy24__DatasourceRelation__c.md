# Datasource Relation (sfy24__DatasourceRelation__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Datasource Relation Name (Text)

## Fields (14)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Datasource__c | Datasource | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__Datasource__r; child relationship sfy24__DatasourceRelation__r) |
| sfy24__DeveloperName__c | Developer Name | Text | length 128; externalId; unique |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__JunctionObjectRelation__c | Junction Object Relation Name | Text | length 255; help: Relation name to the selected event object of the datasource. Leave empty to use a 1:n relation |
| sfy24__JunctionObjectType__c | Junction Object Type | Text | length 255; help: Junction object api name |
| sfy24__JunctionRelationField__c | Junction Relation Fieldname | Text | length 255 |
| sfy24__JunctionRelationName__c | Junction Relation Name | Text | length 255 |
| sfy24__PredecessorDatasource__c | Predecessor Datasource | Lookup | Lookup → sfy24__DataSource__c (relationship sfy24__PredecessorDatasource__r; child relationship sfy24__PredecessorDatasourceRelation__r); required |
| sfy24__PredecessorLagReference__c | Predecessor Lag Reference Field | Text | length 255; help: Specifies a delay between the end/start of a predecessor task and the start/finish of this task. Use it to add a buffer (lag) or overlap (lead) time. The lag t… |
| sfy24__PredecessorLagTypeReference__c | Predecessor Lag Type Reference | Text | length 255; help: Specifies how a delay (lag/lead time) is applied between predecessor and successor tasks. Examples include End-to-Start (2), Start-to-Start (0), End-to-End (3)… |
| sfy24__ReferenceField__c | Reference Field | Text | length 255; help: To establish predecessor relationships or a hierarchy, create a reference field pointing to the Event object or a junction object. |
| sfy24__StrictConstraint__c | Strict Constraint | Checkbox | default `false`; help: A strict constraint forces a dependent task to wait for its predecessor to start. Disabling this allows the dependent task to start independently while still m… |
| sfy24__StrictConstraintReference__c | Strict Constraint Reference | Text | length 255 |
| sfy24__Type__c | Type | Picklist | restricted; values: `Hierarchy`, `Dependency`; required; help: A hierarchy defines a parent-child relationship. An underlying event is considered a child of a higher-level, or parent, event. This structure is used to organ… |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
