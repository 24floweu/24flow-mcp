# OperationRun__c (sfy24__OperationRun__c)

- App: scheduling
- Kind: Custom Object

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__SchedMtoOperationEquipmentName__c | Operation Equipment Name | Formula | formula (returns Text) |
| sfy24__SchedMtoQuantityCompleted__c | Quantity Completed | Number | precision 18, scale 2; default `0`; help: Set this field with the completed quantity during the run. This field is used to determine new operation runs if the operation has delay/postponed/needs to be… |
| sfy24__SchedMtoQuantityRequired__c | Quantity Required | Number | precision 18, scale 2; default `0`; help: Quantity to be finished during this operation run / slot. This number is calculated automatic when flag Operation Run Calculate Run Quantity is set in the cust… |
| sfy24__SchedMtoQuantityRequiredCumulative__c | Quantity Required Cumulative | Number | precision 18, scale 2; default `0` |

## Child relationships

- sfy24__SchedMtoOperationCapa__c.sfy24__OperationRun__c (relationship `sfy24__OperationCapacityCalculations__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
