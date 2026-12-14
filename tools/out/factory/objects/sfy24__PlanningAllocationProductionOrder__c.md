# Planning Allocation Production Order (sfy24__PlanningAllocationProductionOrder__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The planning allocation for the production orders derived from the record set in Planning Allocation General by the planning service (or value has been immediately set). It is usually set from the min and max operation start/end date.
- Name field: Number (AutoNumber, format PAPO-{0})

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 128; externalId; unique |
| sfy24__PlannedStart__c | Planned Start | DateTime |  |
| sfy24__PlannedStop__c | Planned Stop | DateTime |  |
| sfy24__PlanningAllocationGeneral__c | Planning Allocation General | Lookup | Lookup → sfy24__PlanningAllocationSource__c (relationship sfy24__PlanningAllocationGeneral__r; child relationship sfy24__PlanningAllocationsProductionOrder__r); help: No master/detail relation because it is possible that there is no general planning allocation based on the company's context. E.g. planning service is not used… |
| sfy24__PlanningVersion__c | Planning Version | MasterDetail | MD → sfy24__PlanningVersion__c (relationship sfy24__PlanningVersion__r; child relationship sfy24__Planning_Allocations_Production_Order__r) |
| sfy24__ProductionOrder__c | Production Order | MasterDetail | MD → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__PlanningAllocationsProduction_Order__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
