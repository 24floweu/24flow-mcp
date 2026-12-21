# Team Equipment (sfy24__TeamEquipment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Team Equipment Name (AutoNumber, format TE-{00000})

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Equipment__c | Equipment | MasterDetail | MD → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__TeamEquipments__r) |
| sfy24__Team__c | Team | MasterDetail | MD → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__TeamEquipments__r) |

## Child relationships

- sfy24__EmployeePlanning__c.sfy24__Team_Equipment__c (relationship `sfy24__Employee_Planning__r`)
- sfy24__OverallEquipmentEfficiency__c.sfy24__Team_Equipment__c (relationship `sfy24__OEE_Overall_Equipment_Effectiveness__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
