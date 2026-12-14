# WMS Location (sfy24__WmsLocation__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: A Warehouse Management Location is part of a WMS Zone and marks a certain coordinate where the products are stored.
- Name field: Name (Text)

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__WMSZone__c | WMS Zone | Lookup | Lookup → sfy24__WmsZone__c (relationship sfy24__WMSZone__r; child relationship sfy24__WMSLocations__r) |

## Child relationships

- sfy24__WmsProductMovement__c.sfy24__FromLocation__c (relationship `sfy24__Product_Movements_From__r`)
- sfy24__WmsProductMovement__c.sfy24__ToLocation__c (relationship `sfy24__Product_Movements_To__r`)
- sfy24__WmsProductStock__c.sfy24__Location__c (relationship `sfy24__WMSProductsStock__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
