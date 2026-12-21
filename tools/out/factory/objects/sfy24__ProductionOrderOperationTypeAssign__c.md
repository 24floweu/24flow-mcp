# Operation Type Assignment (sfy24__ProductionOrderOperationTypeAssign__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format WPTA-{0000})

## Fields (17)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Duration_Type__c | Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second` |
| sfy24__Estimated_Duration__c | Estimated Duration | Number | precision 18, scale 2; help: Estimated duration for the operation to complete for this particular assignments. Preceeds the estimated duration set in the work order type.Input is used to c… |
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__GenerateOperation__c | Generate Operation | Checkbox | default `true`; help: Generate the operations from the operation type set here when the project is created. |
| sfy24__NonTouchTimeBeforeDurationType__c | Non-Touch Before Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time (Before Touch) field. |
| sfy24__NonTouchTimeBeforeQRM__c | Non-Touch Time (Before Touch) | Number | precision 18, scale 2; help: QRM: whitespace / non-touch time before touch time. Set the time unit in the Non-Touch Time (Before Touch) Duration Type field. This value overrides the Operat… |
| sfy24__NonTouchTimeDurationType__c | Non-Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time field. |
| sfy24__NonTouchTimeQRM__c | Non-Touch Time | Number | precision 18, scale 2; help: QRM : whitespace / non-touch time => the time that is not working on a product. Set the time unit in the Non-Touch Time Duration Type field. Take notice that t… |
| sfy24__POLCA_Quantity__c | POLCA Quantity | Checkbox | default `false`; help: When checked: required POLCA cards is multiplied by the production order quantity. |
| sfy24__POLCA_Required_Cards__c | POLCA Required Cards | Number | precision 10, scale 0; default `1`; help: Quantity based POLCA: the number of cards this operation requires. |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__Predecessor__r; child relationship sfy24__ProductionOperationTypePredecessor__r); help: Set a predecessor operation type to make sure that in the production order the current operation cannot be started if the predecessor is not finished. If you d… |
| sfy24__ProductionOrderType__c | Production Order Type | MasterDetail | MD → sfy24__ProductionOrderType__c (relationship sfy24__ProductionOrderType__r; child relationship sfy24__Operation_Type_Assignments__r) |
| sfy24__Sequence__c | Sequence | Number | precision 5, scale 0; help: Enter a sequence number on which the operations are sorted in production order. Take notice that this is only a sorting number there will be no check if the pr… |
| sfy24__Sub_Type__c | Operation Type | Lookup | Lookup → sfy24__Operation_Type__c (relationship sfy24__Sub_Type__r; child relationship sfy24__ProductionOrdOperationTypeAssignmentsSub__r) |
| sfy24__Team__c | Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__ProductionOrderOperationType_Assignments__r); help: Default team assigned when operation is generated from a project. This value preceeds the team chosen in the work order type. |
| sfy24__TouchTimeDurationType__c | Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Touch Time field. |
| sfy24__TouchTimeQRM__c | Touch Time | Number | precision 18, scale 2; help: gray space / touch time: the time that it is working on the product. Set the time unit in the Touch Time Duration Type field. Take notice that the Touch Time v… |

## Child relationships

- sfy24__Operation__c.sfy24__Production_Oper_Type_Assign_Predecessor__c (relationship `sfy24__Operations__r`)
- sfy24__Operation__c.sfy24__Production_Operation_Type_Assignment__c (relationship `sfy24__OperationsAssignment__r`)
- sfy24__ProdOrderOperTypeAssignDependency__c.sfy24__FromOperationTypeAssignment__c (relationship `sfy24__FromOperTypeAssignDependencies__r`)
- sfy24__ProdOrderOperTypeAssignDependency__c.sfy24__ToOperationTypeAssignment__c (relationship `sfy24__ToOperTypeAssignDependencies__r`)
- sfy24__ProductionOperationTypeAssignPrdct__c.sfy24__ProductionOperationTypeAssign__c (relationship `sfy24__ProductionOperationTypeAssignPrdcts__r`)
- sfy24__ProductionOrderOperationTypeAssign__c.sfy24__Predecessor__c (relationship `sfy24__ProductionOperationTypePredecessor__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
