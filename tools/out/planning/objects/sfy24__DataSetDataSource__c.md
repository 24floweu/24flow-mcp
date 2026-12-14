# Dataset Datasource (sfy24__DataSetDataSource__c)

- App: planning
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Name (AutoNumber, format A-{00000})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DataSource__c | Data Source | MasterDetail | MD → sfy24__DataSource__c (relationship sfy24__DataSource__r; child relationship sfy24__Dataset_Data_Sources_del__r); help: The data source you want to add to this dataset. |
| sfy24__Default_Selected__c | Default Selected | Checkbox | default `false` |
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__Planning_Dataset__c | Planning Dataset | MasterDetail | MD → sfy24__DataSet__c (relationship sfy24__Planning_Dataset__r; child relationship sfy24__Dataset_Data_Sources__r) |
| sfy24__RootNode__c | Root Node | Checkbox | default `false`; help: Checking this option marks a datasource as "Root/ Project level." When you do this, the objects from that datasource will be treated as projects and will appea… |
| sfy24__ShowResourceCapacity__c | Show Resource Capacity | Checkbox | default `true`; help: Shows the resource capacity of this datasource in this data set. Uncheck it for a datasource whose resources have no capacity of their own, e.g. the employees… |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
