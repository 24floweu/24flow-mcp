# Product2 (Product2)

- App: factory
- Kind: Standard Object extension (no object-meta in this app)

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__Lead_Time__c | Lead Time | Number | precision 8, scale 2 |
| sfy24__Location__c | Location | Text | length 20 |
| sfy24__ProductionOrderType__c | Production Order Type | Lookup | Lookup → sfy24__ProductionOrderType__c (relationship sfy24__ProductionOrderType__r; child relationship sfy24__Products__r) |
| sfy24__QuantityStock__c | Total Stock | Number | precision 18, scale 2; default `0`; help: Quantity in stock. Derived as a sum from the stock in batches which on its turn is set by the stock in sapb1. |
| sfy24__QuantityStockConsInAfterQC__c | Stock Consignment In After QC | Number | precision 18, scale 0; default `0`; help: Incoming Goods after QC. (stock in 22) |
| sfy24__QuantityStockConsInBeforeQC__c | Stock Consignment In Before QC | Number | precision 18, scale 0; default `0`; help: Incoming Goods after QC. (stock in 21) |
| sfy24__QuantityStockConsumed__c | Stock Consumed | Number | precision 18, scale 0; default `0`; help: Stock that is consumed on running production orders. |
| sfy24__QuantityStockForProduction__c | Stock production | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__QuantityStockInAfterQC__c | Stock In After QC | Number | precision 18, scale 0; help: Incoming Goods after QC. (stock in 02) |
| sfy24__QuantityStockInBeforeQC__c | Stock In before QC | Number | precision 18, scale 0; default `0`; help: Incoming Goods before QC. (stock in 01) |
| sfy24__QuantityStockPackaging__c | Stock packaging | Number | precision 18, scale 2; help: Packaging (stock in 06) |
| sfy24__Verpakking__c | Verpakking | Text | length 18; default `'OFB'` |

## Child relationships

- sfy24__Batch__c.sfy24__Product__c (relationship `sfy24__Batches__r`)
- sfy24__ClassificationRecordValues__c.sfy24__Product__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__Equipment__c.sfy24__Product__c (relationship `sfy24__Equipments__r`)
- sfy24__InboundDeliveryLine__c.sfy24__Product__c (relationship `sfy24__InboundDeliveryLines__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Product__c (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__Operation_Product__c.sfy24__Product__c (relationship `sfy24__Operation_Products__r`)
- sfy24__OperationInputTrace__c.sfy24__Product__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__ProductionOperationTypeAssignPrdct__c.sfy24__Product__c (relationship `sfy24__ProductionOrderOperationTypeAssign__r`)
- sfy24__ProductionOrder__c.sfy24__Product__c (relationship `sfy24__ProductionOrders__r`)
- sfy24__SchedMtoProductionMatrix__c.sfy24__Product__c (relationship `sfy24__ProductionMatrix__r`)
- sfy24__SerialNumber__c.sfy24__Product__c (relationship `sfy24__Serial_Numbers__r`)
- sfy24__WmsProductMovement__c.sfy24__Product__c (relationship `sfy24__Product_Movements__r`)
- sfy24__WmsProductStock__c.sfy24__Product__c (relationship `sfy24__WMSProductsStock__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
