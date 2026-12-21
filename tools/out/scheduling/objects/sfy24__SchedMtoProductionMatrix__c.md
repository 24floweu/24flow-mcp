# Production Matrix (sfy24__SchedMtoProductionMatrix__c)

- App: scheduling
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Object in which a matrix of data can be store to fetch in Dynamic calculation of Time or Quantity (interface SchedMtoDynamicTimeCalculator or SchedMtoDynamicQuantityCalculator). It is used as an example in the implementation class SchedMtoProductionMatrixQntyCalc.
- Name field: Production Matrix Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__ItemsPerHour__c | Items Per Hour | Number | precision 18, scale 2; help: The number of items per hour the number of employees should be able to produce. |
| sfy24__NumberOfEmployees__c | Number Of Employees | Number | precision 4, scale 0; help: The number of employees that are working on the product during the timeslot. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__ProductionMatrix__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
