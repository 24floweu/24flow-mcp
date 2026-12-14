# Operation Employee (sfy24__Operation_Employee__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Number (AutoNumber, format OE-{0000000})

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Color__c | Color | Text | length 255 |
| sfy24__Color_Text__c | Color Text | Text | length 128; default `"#000000"` |
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Operation_Employees__r); help: The owner of this record will change to the user set in the employee data upon save. |
| sfy24__EndDate__c | EndDate | Formula | formula (returns DateTime) |
| sfy24__EventName__c | EventName | Formula | formula (returns Text) |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Operation_Employees__r) |
| sfy24__Planned_End_Date__c | Planned End Date | DateTime |  |
| sfy24__Planned_Start_Date__c | Planned Start Date | DateTime |  |
| sfy24__StartDate__c | StartDate | Formula | formula (returns DateTime) |
| sfy24__Team__c | Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__Operation_Employees__r) |
| sfy24__Team_Name__c | Team | Formula | formula (returns Text) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
