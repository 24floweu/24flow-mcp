# WMS Product Movement (sfy24__WmsProductMovement__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Product Movements in the warehouse for production orders/operations/transfers/...
- Name field: Number (AutoNumber, format PM-{0})

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Description__c | Description | Text | length 255 |
| sfy24__External_Id__c | External Id | Text | length 128; externalId; unique |
| sfy24__FromLocation__c | From Location | Lookup | Lookup → sfy24__WmsLocation__c (relationship sfy24__FromLocation__r; child relationship sfy24__Product_Movements_From__r) |
| sfy24__FromZone__c | From Zone | Lookup | Lookup → sfy24__WmsZone__c (relationship sfy24__FromZone__r; child relationship sfy24__Product_Movements_From__r) |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Product_Movements__r) |
| sfy24__OperationProduct__c | Operation Product | Lookup | Lookup → sfy24__Operation_Product__c (relationship sfy24__OperationProduct__r; child relationship sfy24__Product_Movements__r) |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Product_Movements__r) |
| sfy24__Production_Order__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Product_Movements__r) |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2 |
| sfy24__ToLocation__c | To Location | Lookup | Lookup → sfy24__WmsLocation__c (relationship sfy24__ToLocation__r; child relationship sfy24__Product_Movements_To__r) |
| sfy24__ToZone__c | To Zone | Lookup | Lookup → sfy24__WmsZone__c (relationship sfy24__ToZone__r; child relationship sfy24__Product_Movements_To__r) |
| sfy24__Type__c | Type | Picklist | global value set `WmsProductMovementType`; restricted; values: `Issue`, `Receipt`, `Transfer` |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
