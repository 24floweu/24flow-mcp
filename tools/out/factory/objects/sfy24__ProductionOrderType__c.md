# Production Type (sfy24__ProductionOrderType__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Production Type Name (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__isPredecessorFromSequence__c | Set Predecessor from sequence | Checkbox | default `false`; help: Flag this in case the production order operations predecessor field must be set depending on the given Sequence number in the Operation Type Assignment. (this… |
| sfy24__RoutingLogic__c | Routing Logic | Picklist | global value set `Routing_Logic`; restricted; values: `Sequence`, `Dependency`; help: Sequence generates linear routings. Dependency generates operation dependencies from type templates and uses dependency based routing. Copied to the production… |
| sfy24__Type__c | DEPRECATED: Type | Picklist | values: `Main`; default `Main` |
| sfy24__WIP_Control_System__c | WIP Control System | Picklist | global value set `WIP_Control_System`; restricted; values: `KANBAN`, `CONWIP`, `POLCA`, `POLCA Time` |

## Child relationships

- Product2.sfy24__ProductionOrderType__c (relationship `sfy24__Products__r`)
- sfy24__ProdOrderOperTypeAssignDependency__c.sfy24__ProductionOrderType__c (relationship `sfy24__OperTypeAssignDependencies__r`)
- sfy24__ProductionOperationTypeAssignPrdct__c.sfy24__Production_Order_Type__c (relationship `sfy24__Production_Operationtype_Assign_Products__r`)
- sfy24__ProductionOrder__c.sfy24__ProductionOrderType__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__ProductionOrderOperationTypeAssign__c.sfy24__ProductionOrderType__c (MD) (relationship `sfy24__Operation_Type_Assignments__r`)
- sfy24__ProductionOrderTypeAssignment__c.sfy24__Main_Type__c (MD) (relationship `sfy24__ProductionOrderTypeAssignments__r`)
- sfy24__ProductionOrderTypeAssignment__c.sfy24__Sub_Type__c (relationship `sfy24__ProductionOrderTypeAssignments_Sub__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
