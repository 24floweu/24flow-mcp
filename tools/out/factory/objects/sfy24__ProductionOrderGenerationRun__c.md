# Production Order Generation Run (sfy24__ProductionOrderGenerationRun__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Junction between a generation run and production orders that belong to that run’s scope. Ensures queueables and cleanup logic never process or unflag orders outside the run that started them.
- Name field: Production Order Generation Run Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__GenerationRun__c | Generation Run | MasterDetail | MD → sfy24__GenerationRun__c (relationship sfy24__GenerationRun__r; child relationship sfy24__ProductionOrderGeneration_Runs__r); help: Parent run this production order belongs to. |
| sfy24__IsRoot__c | Is Root | Checkbox | default `false`; help: True if this PO was explicitly enqueued as a root; false if added only as expanded hierarchy. |
| sfy24__ProductionOrder__c | Production Order | MasterDetail | MD → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__ProductionOrderGenerationRuns__r); help: Production order included in this run’s scope for processing and flag cleanup. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
