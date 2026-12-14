# WMS Product Stock (sfy24__WmsProductStock__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Product Stock Overview.
- Name field: Stock Name (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__Location__c | Location | Lookup | Lookup → sfy24__WmsLocation__c (relationship sfy24__Location__r; child relationship sfy24__WMSProductsStock__r); help: No master/detail because possibility exists that location tracking is not required (only zone) or that other objects (from external wms) are used. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__WMSProductsStock__r) |
| sfy24__TotalQuantity__c | Total Quantity | Number | precision 18, scale 2 |
| sfy24__Zone__c | Zone | Lookup | Lookup → sfy24__WmsZone__c (relationship sfy24__Zone__r; child relationship sfy24__WMSProductsStock__r); help: No master detail because it could be that other objects (from external wms) are used. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
