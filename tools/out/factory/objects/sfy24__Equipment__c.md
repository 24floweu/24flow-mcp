# Equipment (sfy24__Equipment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Equipment Name (Text)

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Equipments__r) |
| sfy24__ANDON_Status__c | ANDON Status | Picklist | restricted; values: `Green` (Running), `Orange` (Warning Problem), `Red` (Halted), `White` (Completed), `Blue` (Quality Problem); default `Green`; help: Green: All good Orange: Maintenance required Red: Unplanned stop |
| sfy24__External_Id__c | External Id | Text | length 200; externalId; unique |
| sfy24__IdealCycleTime__c | Ideal Cycle Time | Number | precision 18, scale 2; help: The theoretical top speed of the machine. |
| sfy24__Parts_Per_Cycle__c | Parts Per Cycle | Number | precision 18, scale 0; default `1`; help: Count of parts that the machine produces in one cycle |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Equipments__r) |
| sfy24__Serial_Number__c | Serial Number | Text | length 80 |

## Child relationships

- sfy24__ClassificationRecordValues__c.sfy24__Equipment__c (relationship `sfy24__ClassificationRecordValues__r`)
- sfy24__Equipment_Assignment__c.sfy24__Equipment__c (relationship `sfy24__Asset_Assignments__r`)
- sfy24__EquipmentPlanning__c.sfy24__Equipment__c (MD) (relationship `sfy24__Equipment_Planning__r`)
- sfy24__Incident__c.sfy24__Equipment__c (relationship `sfy24__Incidents__r`)
- sfy24__Operation__c.sfy24__SchedMtoEquipment__c (relationship `sfy24__SchedMtoOperations__r`)
- sfy24__OverallEquipmentEfficiency__c.sfy24__Equipment__c (relationship `sfy24__OEE_Overall_Equipment_Effectiveness__r`)
- sfy24__PlanningAllocationOperation__c.sfy24__Equipment__c (relationship `sfy24__PlanningAllocationsOperationEquipment__r`)
- sfy24__SchedMtoEquipmentCapacity__c.sfy24__Equipment__c (MD) (relationship `sfy24__Equipment_Capacities__r`)
- sfy24__TeamEquipment__c.sfy24__Equipment__c (MD) (relationship `sfy24__TeamEquipments__r`)

## Validation rules

(none)

## Record types

- Machine
- Tools

## Field sets

- ANDON
