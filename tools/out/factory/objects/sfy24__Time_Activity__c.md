# Time Activity (sfy24__Time_Activity__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Activity Name (Text)

## Fields (16)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Activity_Code__c | Activity Code | Text | length 128; externalId; help: To filter or group certain type of activities. |
| sfy24__Activity_Icon__c | Activity Icon | Text | length 64; help: Icon that represents the time activity. Use https://www.lightningdesignsystem.com/icons/ for the icon names. |
| sfy24__CreateOutputTracing__c | Create Output Tracing | Checkbox | default `true`; help: When enabled, stopping a time entry with a completed quantity creates an Operation Output Trace (Type = Output) for that quantity. |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__isActive__c | Active | Checkbox | default `true` |
| sfy24__PercentageCompletionDenominator__c | PoC Denominator Field | Text | length 255; default `"sfy24__Quantity_Required__c"`; help: Operation field API name for the PoC denominator (e.g. sfy24__Quantity_Required__c). Only used when Stop Type is Quantity and Set Operation Qty Compl. & Perc.… |
| sfy24__PercentageCompletionNumerator__c | PoC Numerator Field | Text | length 255; default `"sfy24__Quantity_Completed__c"`; help: Operation field API name for the PoC numerator (e.g. sfy24__Quantity_Completed__c). Only used when Stop Type is Quantity and Set Operation Qty Compl. & Perc. C… |
| sfy24__SetOperationQtyCompleted__c | Set Operation Qty Compl. & Perc. Compl. | Checkbox | default `true`; help: Updates Operation qty (SUM of Time Entry quantities) and %. Quantity stop: auto-calc % from PoC Numerator/Denominator fields. Progress stop: latest stop %. Pai… |
| sfy24__Stop_Require_Comment__c | Require comment at stop | Checkbox | default `false`; help: Require a comment when stop. |
| sfy24__Stop_require_confirmflag__c | DEPRECATE Require a confirm flag at stop | Checkbox | default `false`; help: Always require a confirmation flag when stopping. Prerequisite:Set Confirm Flag value in dropdown Stop type. |
| sfy24__Stop_Require_Input__c | Require input at stop | Checkbox | default `false`; help: Toggle to make the input field (quantity, progress, ...) on time entry, that appears based on the stop type, required or not. |
| sfy24__Stop_require_percentage_completion__c | DEPRECATE Require percentage completion | Checkbox | default `false`; help: Always require a percentage of completion (or change) when stopping. Prerequisite:Set Percentage Of Completion value in dropdown Stop type. |
| sfy24__Stop_require_quantity__c | DEPRECATE Require quantity at stop | Checkbox | default `false`; help: Always require a quantity when stopping. Prerequisite:Set Confirm Quantity value in dropdown Stop type. |
| sfy24__StopType__c | Stop Type | Picklist | restricted; values: `Confirm Quantity` (Quantity), `Confirm Flag` (Finished), `Percentage of completion` (Progress); help: Quantity: enter completed quantity on stop. Progress: enter % complete on stop. Finished: confirm finished on stop (with Set Is Finished Operation, can mark th… |
| sfy24__Update_Operation_Status__c | Set Is Finished Operation | Checkbox | default `true`; help: May set Operation Is Finished when qty ≥ required, % ≥ 100, or Stop Type is Finished and confirmed. Does not update Operation qty/%. Use Stop Type Finished for… |
| sfy24__Weight__c | Weight | Number | precision 18, scale 0; help: Weight determines the order of items in the list. |

## Child relationships

- sfy24__Time_Entry__c.sfy24__Time_Activity__c (relationship `sfy24__Time_Entries__r`)
- sfy24__TimeActivityPresets__c.sfy24__TimeActivity__c (MD) (relationship `sfy24__TimeActivityPresets__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
