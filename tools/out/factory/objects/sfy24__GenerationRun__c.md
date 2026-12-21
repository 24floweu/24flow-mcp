# Generation Run (sfy24__GenerationRun__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Represents one logical production-order generation run (async chain or linked sync scope). Links initiating user, timing, outcome, and correlation id so concurrent runs stay isolated, flags can be cleared safely for this scope only, and logs can be traced back to a single action.
- Name field: Generation Run Name (Text)

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AsyncJobId__c | Async Job Id | Text | length 255; help: Id of a key Async Apex job (e.g. first or last queueable) for cross-check in Setup → Apex Jobs. |
| sfy24__CompletedDateTime__c | Completed | DateTime | help: When the run reached a terminal state (success, partial success, or failed). |
| sfy24__CorrelationId__c | Correlation Id | Text | length 255; help: Stable id for this run; use to tie Apex jobs, logs, and support tickets to one user action. |
| sfy24__ErrorSummary__c | Error Summary | LongTextArea | length 131072; help: Short summary when the run failed or had errors; detail lives in '24 Log'. |
| sfy24__InitiatedBy__c | Initiated By | Lookup | Lookup → User (relationship sfy24__InitiatedBy__r; child relationship sfy24__GenerationRuns__r); help: User whose save or action created this run. |
| sfy24__RootContext__c | Root Context | LongTextArea | length 131072; help: Optional serialized context when junction rows are not used; prefer junction for large scopes (Production Order Generation Run). |
| sfy24__StartedDateTime__c | Started | DateTime | help: When async processing for this run was first recorded as started. |
| sfy24__Status__c | Status | Picklist | restricted; values: `queued`, `in progress`, `finished successfully`, `failed`, `finished with some row-level errors`; help: Lifecycle of the run: queued, in progress, finished successfully, failed, or finished with some row-level errors. |

## Child relationships

- sfy24__ProductionOrderGenerationRun__c.sfy24__GenerationRun__c (MD) (relationship `sfy24__ProductionOrderGeneration_Runs__r`)
- sfy24__X24Log__c.sfy24__GenerationRun__c (relationship `sfy24__X24Logs__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
