# Operation Input Trace (sfy24__OperationInputTrace__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: This object stores the operation products consumed during a operation.
- Name field: Operation Input Trace Name (AutoNumber, format OIT-{0000})

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__OperationInputTraces__r); help: The employee that made this Operation Input Trace. |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationInputTraces__r); help: The operation on which an operator has consumed the products. |
| sfy24__OperationProduct__c | Operation Product | MasterDetail | MD → sfy24__Operation_Product__c (relationship sfy24__OperationProduct__r; child relationship sfy24__OperationInputTraces__r); help: The operation product that is consumed. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__OperationInputTraces__r); help: The Input Trace is directly linked to the Product. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__OperationInputTraces__r); help: The production order linked to the operation of this operation input trace. |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2; help: The amount of operation products that are consumed. |
| sfy24__Start__c | Start | DateTime | default `NOW()`; help: The operator's product consumption start time. |
| sfy24__Stop__c | Stop | DateTime | default `NOW()`; help: The operator's product consumption stop time. |
| sfy24__Type__c | Type | Picklist | restricted; values: `Input`, `Scrap`; default `Input`; help: Defines the type of product that is used (ex. Input, Scrap) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
