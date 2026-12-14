# WMS Zone (sfy24__WmsZone__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: A Warehouse Management Zone classifies a set of locations that share common properties. A warehouse is divided into multiple zones based on its attributes, like package type and velocity codes. Inventory for a SKU is either stocked in a specific zone or in multiple zones and locations.
- Name field: Name (Text)

## Fields (1)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |

## Child relationships

- sfy24__WmsLocation__c.sfy24__WMSZone__c (relationship `sfy24__WMSLocations__r`)
- sfy24__WmsProductMovement__c.sfy24__FromZone__c (relationship `sfy24__Product_Movements_From__r`)
- sfy24__WmsProductMovement__c.sfy24__ToZone__c (relationship `sfy24__Product_Movements_To__r`)
- sfy24__WmsProductStock__c.sfy24__Zone__c (relationship `sfy24__WMSProductsStock__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
