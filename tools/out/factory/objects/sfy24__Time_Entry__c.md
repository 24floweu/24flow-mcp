# Time Entry (sfy24__Time_Entry__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Time Entry (Text)

## Fields (17)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Comment__c | Comment | TextArea |  |
| sfy24__Confirm__c | Completed | Checkbox | default `false`; help: This flag will set the Is Finished flag in the operation. Automatically triggered if the percentage of completion is 100 % or when quantity completed = quantit… |
| sfy24__Duration_Hours__c | Duration Hours | Formula | formula (returns Number); precision 18, scale 2; help: Time between Start and Stop, expressed in hours. |
| sfy24__DurationMinutes__c | Duration Minutes | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Time_Entries__r); help: The employee that registered this time entry. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__MctWeeklyWorkingMin__c | Weekly Working (min.) | Number | precision 18, scale 2; default `2400`; help: Used for MCT. The system can convert actual working time to calendar time by using the value of the step record set in the given 'Weekly Working Minutes Field'… |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Time_Entries__r); help: The operation for which time has been registered. |
| sfy24__Percentage_completion__c | Percentage of completion | Percent | precision 3, scale 0; default `0`; help: Value set here is copied to the operation. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__Time_Entries__r); help: The production order for which time has been registered. |
| sfy24__Quantity_Completed__c | Quantity Completed | Number | precision 18, scale 2; help: Value set here is copied to the operation. |
| sfy24__QuantityRequired__c | Quantity Required | Formula | formula (returns Number); precision 18, scale 2; help: Required quantity from the related operation. |
| sfy24__Start__c | Start | DateTime | help: Date/timestamp of start time registration. |
| sfy24__Stop__c | Stop | DateTime | help: Date/timestamp of stop time registration. |
| sfy24__StopType__c | Stop Type | Formula | formula (returns Text) |
| sfy24__Time_Activity__c | Time Activity | Lookup | Lookup → sfy24__Time_Activity__c (relationship sfy24__Time_Activity__r; child relationship sfy24__Time_Entries__r); required |
| sfy24__Time_Entry_Name__c | Time Entry Name | Text | length 255; help: Made from time entry start and related fields names: start - employee name - operation name - time activity type. |

## Child relationships

- sfy24__Operation_Output_Trace__c.sfy24__Time_Entry__c (relationship `sfy24__Operation_Output_Traces__r`)

## Validation rules

- Example_Do_Not_Start_When_ProdOrd_Is_New (inactive): The project is still in status New.
- Time_Activity_requires_a_comment (active): To stop the current activity you need to enter a comment.
- Time_Activity_requires_a_volume (active): This activity requires setting a percentage of completion. Also the given percentage of completion must be bigger then the one set in the operation.

## Record types

(none)

## Field sets

(none)
