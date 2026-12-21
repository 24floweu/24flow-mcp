# 24Logs (sfy24__X24Log__c)

- App: 24utils
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: 24Log Name (AutoNumber, format ERR-{00000})

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AppContext__c | App/ Context | Text | length 255 |
| sfy24__AsyncJobId__c | Async Job Id | Text | length 255; help: Async Apex job id when this entry was produced from a queueable/finalizer. |
| sfy24__Level__c | Level | Picklist | values: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`; required |
| sfy24__Message__c | Message | Text | length 255 |
| sfy24__Phase__c | Phase | Text | length 255; help: Queueable or helper name (e.g. step in the chain) for quick filtering. |
| sfy24__Reference__c | Reference | Text | length 255 |
| sfy24__RelatedId__c | Related Id | Text | length 255 |
| sfy24__Severity__c | Severity | Picklist | restricted; values: `Information`, `Low`, `Medium`, `High`, `Critical`; help: Impact/noise level of this log line for filtering and alerts. Information:Expected trace (step started/finished, counts); no failure. Low:Row-level or recovera… |
| sfy24__StackTrace__c | Stack Trace | LongTextArea | length 50000 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
