# Production Order (sfy24__ProductionOrder__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (50)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__ProductionOrderCustomer__r) |
| sfy24__ActualEndDateTime__c | Actual End DT | DateTime | help: Filled automatically when the production order is completed. |
| sfy24__ActualStartDateTime__c | Actual Start DT | DateTime | help: Filled automatically when the production order starts. |
| sfy24__Address__c | Address | Lookup | Lookup → sfy24__SapB1Address__c (relationship sfy24__Address__r; child relationship sfy24__ProductionOrders__r) |
| sfy24__Capacity_Problem__c | Capacity Problem | Checkbox | default `false` |
| sfy24__Contact__c | Contact | Lookup | Lookup → Contact (relationship sfy24__Contact__r; child relationship sfy24__ProductionOrders__r) |
| sfy24__Customer_Product_Number__c | Customer Product Number | Text | length 255; help: The product number reference used by the customer. |
| sfy24__Delivery_Date__c | Delivery Date | Date |  |
| sfy24__DisableOperationRoutingEvent__c | Disable Operation Routing Event | Checkbox | default `false`; help: Do not publish the operation routing event for related Operation Routings. |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Generation_Mode__c | Generation Mode (create) | Picklist | restricted; values: `Disable`, `Immediate`, `Scheduled`; default `Disable`; help: Manages the generation of suborders, operations,-products,- skills and- routings upon production order creation from a Production Type. Immediate=launch immedi… |
| sfy24__GenFull__c | Generate Full | Checkbox | default `false`; help: Flag if the entire production order chain must be executed in the background. This means generating sub production orders, operations, operation sequence/hiera… |
| sfy24__GenOperations__c | Generate Operations | Checkbox | default `false`; help: Generates sub production orders and operations, then operation skills and operation products (components). Does not run PO predecessors, operation routing, or… |
| sfy24__GenOpRouting__c | Generate Operation Routing | Checkbox | default `false`; help: Flag if the operations sequence/hierarchy and the operation routing must be generated. This is a chained job in the background. |
| sfy24__GenOpRoutingPerOperation__c | Generate Operation Routing per operation | Checkbox | default `false`; help: Generate an Operation Routing per operation and do not group |
| sfy24__GenOpSummary__c | Generate Operation Summary | Checkbox | default `false`; help: Generate an operation summary (subject - quantity received / quantity required) for existing production orders. Cleared when finished. |
| sfy24__GenPoPredecessors__c | Generate Production Order Predecessors | Checkbox | default `false`; help: Flag if the production order sequence/hierarchy must be generated. |
| sfy24__IsFinished__c | Is finished | Checkbox | default `false`; help: All operations are finished.(>< closed : everything is done, like financial reconcilation) |
| sfy24__IsReleased__c | Is released | Checkbox | default `false`; help: When set, subprojects and operations are released. Use the Is Released marker to set the project status via process builder / flow automatically. The flag is s… |
| sfy24__Operations_Summary__c | Operations Summary | LongTextArea | length 1000; help: Flag field 'Generate Operation Summary' to generate an operations summary (subject - qty received/ qty required) for existing production orders. Can be useful… |
| sfy24__Order_Date__c | Order Date | Date |  |
| sfy24__Parent_ProductionOrder__c | Parent Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Parent_ProductionOrder__r; child relationship sfy24__ProductionOrders__r); help: Required if the production is part of a bigger (parent) production order. |
| sfy24__Planned_End__c | Planned End | Date |  |
| sfy24__Planned_End_DateTime__c | Planned End DT | DateTime |  |
| sfy24__Planned_Start__c | Planned Start | Date |  |
| sfy24__Planned_Start_DateTime__c | Planned Start DT | DateTime |  |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Predecessor__r; child relationship sfy24__ProductionOrderPredecessor__r); help: Selected project must be finished before this one can start. |
| sfy24__Priority__c | Priority | Number | precision 18, scale 0 |
| sfy24__ProdOrdTypeAssignPredecessor__c | Proj Type Assign Predecessor | Lookup | Lookup → sfy24__ProductionOrderTypeAssignment__c (relationship sfy24__ProdOrdTypeAssignPredecessor__r; child relationship sfy24__ProductionOrders__r); help: Technical field to help find the predecessor project. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__ProductionOrders__r); help: Product to produce. |
| sfy24__ProductionOrder_Main_Type__c | Production Order Main Type | Formula | formula (returns Text) |
| sfy24__ProductionOrder_Status__c | Production Order Status | Picklist | global value set `ProductionOrder_Status`; restricted; values: `Scheduled`, `Released`, `In_Progress` (In Progress), `Done` |
| sfy24__ProductionOrderType__c | Production Type | Lookup | Lookup → sfy24__ProductionOrderType__c (relationship sfy24__ProductionOrderType__r; child relationship sfy24__ProductionOrders__r); help: Control/enrich production operations, components and the WIP Control System of a product using production types. Generation in the production order is triggere… |
| sfy24__ProductionOrderTypeAssignment__c | Production Order Type Assignment | Lookup | Lookup → sfy24__ProductionOrderTypeAssignment__c (relationship sfy24__ProductionOrderTypeAssignment__r; child relationship sfy24__ProductionOrdersAssignment__r); help: Technical field necessary to lookup the predecessor project reference. |
| sfy24__Project_Manager__c | Project Manager | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Project_Manager__r; child relationship sfy24__ProductionOrders__r) |
| sfy24__PublishPEAfterOperationRoutingGen__c | Publish PE After Operation Routing Gen | Checkbox | default `false`; help: Publish a platform event when the operation routing generation is done. |
| sfy24__PublishPEPostGen__c | Publish PE After Gen | Checkbox | default `false`; help: Publish a platform event when the operation processing is done |
| sfy24__Purchase_Order__c | Purchase Order | Text | length 255; help: The purchase order number of the customer. |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2; default `1`; help: Quantity to produce |
| sfy24__Quote__c | Quote | Text | length 255 |
| sfy24__Released_Date__c | Released Date | Date | help: Date on which the production order has been released. Set automatically when released flag is set if no value is given OR Sets the Is Released flag automatical… |
| sfy24__ReleasedDateDateTime__c | Released Date DT | DateTime | help: Filled automatically when the production order is released. |
| sfy24__Remarks__c | Remarks | Html | length 131072 |
| sfy24__RoutingLogic__c | Routing Logic | Picklist | global value set `Routing_Logic`; restricted; values: `Sequence`, `Dependency`; help: Sequence uses linear routing predecessors. Dependency uses operation routing dependencies. Value is copied from the production type if not set. |
| sfy24__Sale_Price__c | Sale Price | Currency | precision 18, scale 2 |
| sfy24__Sales_Order__c | Sales Order | Text | length 255 |
| sfy24__Sequence__c | Sequence | Number | precision 4, scale 0 |
| sfy24__SerialNumberProfile__c | Serial Number Profile | Lookup | Lookup → sfy24__SerialNumberProfile__c (relationship sfy24__SerialNumberProfile__r; child relationship sfy24__ProductionOrders__r); help: The serial number profile for production order. This is related to the finished product of the production order. |
| sfy24__WIP_Control_System__c | WIP Control System From Production Type | Formula | formula (returns Text) |
| sfy24__WIP_Control_System_PO__c | WIP Control System | Picklist | global value set `WIP_Control_System`; restricted; values: `KANBAN`, `CONWIP`, `POLCA`, `POLCA Time`; help: Work In Progress Control System. Value is copied from the production type if not set. |

## Child relationships

- sfy24__Batch__c.sfy24__ProductionOrder__c (relationship `sfy24__Batches__r`)
- sfy24__ClassificationRecordValues__c.sfy24__ProductionOrder__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__Equipment_Assignment__c.sfy24__Production_Order__c (relationship `sfy24__Equipment_Assignments__r`)
- sfy24__Incident__c.sfy24__ProductionOrder__c (relationship `sfy24__Incidents__r`)
- sfy24__Operation__c.sfy24__Production_Order__c (relationship `sfy24__Operations__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Production_Order__c (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__Operation_Product__c.sfy24__Production_Order__c (MD) (relationship `sfy24__Operation_Products__r`)
- sfy24__Operation_Routing__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__Operation_Routing__r`)
- sfy24__OperationDependency__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationDependencies__r`)
- sfy24__OperationInputTrace__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__OperationRoutingDependency__c.sfy24__ProductionOrder__c (relationship `sfy24__OperationRoutingDependencies__r`)
- sfy24__OperationScrap__c.sfy24__Production_Order__c (MD) (relationship `sfy24__Operation_Scraps__r`)
- sfy24__PlanningAllocationProductionOrder__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__PlanningAllocationsProduction_Order__r`)
- sfy24__ProductionOrder__c.sfy24__Parent_ProductionOrder__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__ProductionOrder__c.sfy24__Predecessor__c (relationship `sfy24__ProductionOrderPredecessor__r`)
- sfy24__ProductionOrderGenerationRun__c.sfy24__ProductionOrder__c (MD) (relationship `sfy24__ProductionOrderGenerationRuns__r`)
- sfy24__SerialNumberAssignment__c.sfy24__ProductionOrder__c (relationship `sfy24__SerialNumberAssignments__r`)
- sfy24__Time_Entry__c.sfy24__ProductionOrder__c (relationship `sfy24__Time_Entries__r`)
- sfy24__WmsProductMovement__c.sfy24__Production_Order__c (relationship `sfy24__Product_Movements__r`)

## Validation rules

(none)

## Record types

- default

## Field sets

- ReleaseLateness
