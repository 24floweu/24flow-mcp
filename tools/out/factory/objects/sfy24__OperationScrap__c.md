# Operation Scrap (sfy24__OperationScrap__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format OS-{0})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualDate__c | Actual Date | DateTime |  |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationScraps__r) |
| sfy24__Production_Order__c | Production Order | MasterDetail | MD → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Operation_Scraps__r) |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2 |
| sfy24__Reason__c | Reason | Picklist | global value set `ScrapReason`; restricted; values: `Communication errors`, `Improper setup`, `Manual processes`, `Operator error`, `Poor equipment maintenance`, `Poor tool maintenance`, `Poor tool quality`, `Training issues` |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
