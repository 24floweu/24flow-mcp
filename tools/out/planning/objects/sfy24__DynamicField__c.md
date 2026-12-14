# Dynamic Field (sfy24__DynamicField__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Dynamic Field Name (AutoNumber, format DF-{00000})

## Fields (30)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Datasource__c | Datasource | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__Datasource__r; child relationship sfy24__DynamicFields__r) |
| sfy24__DefaultField__c | Default | Checkbox | default `false`; help: Datasource default field - used internally |
| sfy24__DefaultValue__c | Default Value | Text | length 255; help: Default value of the field |
| sfy24__DeveloperName__c | Developer Name | Text | length 128; externalId; unique |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__FieldLabel__c | Field Label | Text | length 255; help: Field label will be used in 24Planning in the user interface. If left empty it will copy the Salesforce Label |
| sfy24__FieldObjectType__c | Field Object Type | Text | length 255 |
| sfy24__FieldReference__c | Field Reference | Text | length 255; required |
| sfy24__FieldReferenceRelationshipName__c | Field Reference Relationship Name | Text | length 255 |
| sfy24__FieldRefRelationNameField__c | Field Ref Relation Name Field | Text | length 255 |
| sfy24__FieldType__c | Field Type | Text | length 255 |
| sfy24__Filter__c | Filter | LongTextArea | length 60000 |
| sfy24__GeneralType__c | General Type | Text | length 255 |
| sfy24__Group__c | Group | Checkbox | default `false`; help: Perform grouping on this field. Note, planning can only group on one field, so the field with the highest order will be used to perform the grouping. This incl… |
| sfy24__GroupingOrder__c | Grouping | Number | precision 18, scale 0; help: Planning supports grouping by only one field. When enabling this option, increase the field's weight to ensure it takes precedence over other active dynamic fi… |
| sfy24__GroupSortDirection__c | Group Sort Direction | Picklist | restricted; values: `ASC` (Ascending), `DESC` (Descending); default `ASC` |
| sfy24__Hidden__c | Hidden | Checkbox | default `false` |
| sfy24__InternalFieldName__c | InternalFieldName | Text | length 255 |
| sfy24__IsValidField__c | Valid Field | Checkbox | default `false`; help: Is this a valid field? To Query |
| sfy24__JunctionFieldReference__c | Junction Field Reference | Text | length 255 |
| sfy24__JunctionRelatedNameField__c | Junction Related Name Field | Text | length 255 |
| sfy24__JunctionRelatedObject__c | Junction Related Object | Text | length 255 |
| sfy24__Order__c | Order | Number | precision 18, scale 0; required; default `0`; help: The fields are ordered from high to low |
| sfy24__ReadOnly__c | Read Only | Checkbox | default `false` |
| sfy24__RelatedObject__c | Related Object | Text | length 255 |
| sfy24__SearchName__c | Search Name | Formula | formula (returns Text) |
| sfy24__SortDirection__c | Sort Direction | Picklist | restricted; values: `ASC` (Ascending), `DESC` (Descending); default `ASC` |
| sfy24__Sorting__c | Sorting | Number | precision 18, scale 0; default `0`; help: Leave empty to disregard while sorting, enter a value to enable sorting. The higher the value, the higher the weight while sorting |
| sfy24__Type__c | Type | MultiselectPicklist | restricted; values: `EVENT` (Event), `UNPLANNED-EVENT` (Unplanned Event), `RESOURCE` (Resource), `GANTT-LEFT-PANE` (Gantt Left Pane), `EVENT_TOOLTIP` (Event Tooltip); default `EVENT`; required |
| sfy24__VirtualField__c | Virtual | Checkbox | default `false`; help: Internal use only |

## Child relationships

- sfy24__DatasourceAssignmentRule__c.sfy24__EventField__c (relationship `sfy24__DatasourceAssignmentEventField__r`)
- sfy24__DatasourceAssignmentRule__c.sfy24__ResourceField__c (relationship `sfy24__DatasourceAssignmentResourceField__r`)
- sfy24__DataSourceDisplaySegment__c.sfy24__DynamicField__c (relationship `sfy24__DisplaySegments__r`)

## Validation rules

- typeContainsResource (active): When you choose the "Resource" type, selecting other types is not allowed, as the object type will never be compatible.

## Record types

(none)

## Field sets

(none)
