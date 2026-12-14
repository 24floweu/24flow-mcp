# Generic Field Mapper (sfy24__Generic_Field_Mapper__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: A generic field mapper for interfaces. Assign a data source (e.g production order) and field (e.g quantity) to a corresponding 24Flow object and field.

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Object__c | Object | MetadataRelationship | Metadata rel → EntityDefinition (relationship sfy24__Object__r; child relationship sfy24__Generic_Fields_Mapper__r); required; help: The 24Flow object to which the data source field must be mapped. |
| sfy24__Object_Field__c | Object Field | MetadataRelationship | Metadata rel → EntityParticle (relationship sfy24__Object_Field__r; child relationship sfy24__Generic_Fields_Mapper__r); required; help: The salesforce field of the salesforce object to which the data source field must be mapped. |
| sfy24__Source__c | Source | Text | length 255; help: Name of the source object or table of the datasource. You can leave this field empty if not required for the interface. |
| sfy24__Source_Field__c | Source Field | Text | length 255; required; help: The data source field that has to be mapped to a salesforce object and field. |
| sfy24__UseAsExternalId__c | Use as External Id | Checkbox | default `false`; help: Use this field as external id for the upsert operation. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
