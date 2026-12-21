# Equipment Assignment (sfy24__Equipment_Assignment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (AutoNumber, format A-{0000})

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CycleCount__c | Cycle Count | Number | precision 18, scale 0 |
| sfy24__Equipment__c | Equipment | Lookup | Lookup → sfy24__Equipment__c (relationship sfy24__Equipment__r; child relationship sfy24__Asset_Assignments__r) |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__EquipmentAssignments__r) |
| sfy24__Production_Order__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Equipment_Assignments__r) |
| sfy24__SerialNumber__c | SerialNumber | Formula | formula (returns Text) |

## Child relationships

- sfy24__OverallEquipmentEfficiency__c.sfy24__EquipmentAssignment__c (relationship `sfy24__OEE_Overall_Equipment_Effectiveness__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
