# Production Type Assignment (sfy24__ProductionOrderTypeAssignment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format PTA-{0000})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__GenerateSubProductionOrder__c | Generate Sub Production Order | Checkbox | default `true`; help: Automatically generate the sub projects from the project types set here. |
| sfy24__Main_Type__c | Main Type | MasterDetail | MD → sfy24__ProductionOrderType__c (relationship sfy24__Main_Type__r; child relationship sfy24__ProductionOrderTypeAssignments__r) |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__ProductionOrderTypeAssignment__c (relationship sfy24__Predecessor__r; child relationship sfy24__ProductionOrder_Type_Predecessor__r) |
| sfy24__Sequence__c | Sequence | Number | precision 4, scale 0; default `10` |
| sfy24__Sub_Type__c | Production Type | Lookup | Lookup → sfy24__ProductionOrderType__c (relationship sfy24__Sub_Type__r; child relationship sfy24__ProductionOrderTypeAssignments_Sub__r); required |

## Child relationships

- sfy24__ProductionOrder__c.sfy24__ProdOrdTypeAssignPredecessor__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__ProductionOrder__c.sfy24__ProductionOrderTypeAssignment__c (relationship `sfy24__ProductionOrdersAssignment__r`)
- sfy24__ProductionOrderTypeAssignment__c.sfy24__Predecessor__c (relationship `sfy24__ProductionOrder_Type_Predecessor__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
