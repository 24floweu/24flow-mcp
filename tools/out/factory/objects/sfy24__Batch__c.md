# Batch (sfy24__Batch__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Batch Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Batches__r) |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Batches__r); help: Select the product for this batch. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__Batches__r) |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2 |

## Child relationships

- sfy24__InboundDeliveryLine__c.sfy24__Batch__c (relationship `sfy24__InboundDeliveryLines__r`)
- sfy24__SerialNumber__c.sfy24__Batch__c (relationship `sfy24__SerialNumbers__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
