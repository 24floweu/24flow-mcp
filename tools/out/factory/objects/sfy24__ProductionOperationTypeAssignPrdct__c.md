# Production Operationtype Assign Product (sfy24__ProductionOperationTypeAssignPrdct__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Number (AutoNumber, format PWTA-{0000})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__ProductionOrderOperationTypeAssign__r) |
| sfy24__Production_Order_Type__c | Production Type | Lookup | Lookup → sfy24__ProductionOrderType__c (relationship sfy24__Production_Order_Type__r; child relationship sfy24__Production_Operationtype_Assign_Products__r); help: Derived automatically from Production Order Work Type Assignment. |
| sfy24__ProductionOperationTypeAssign__c | Production Operation Type Assignment | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__ProductionOperationTypeAssign__r; child relationship sfy24__ProductionOperationTypeAssignPrdcts__r); help: Add required materials |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2; required |
| sfy24__Stock_Type__c | Stock Type | Picklist | global value set `Production_Stock_Type`; restricted; values: `Floor`, `Grab`, `Kitting`, `Warehouse`; help: Used to indicate which process must be applied to get the components. The value selected here is copied into the actual workorder product upon generation. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
