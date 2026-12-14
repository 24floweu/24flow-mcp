# Employee Training (sfy24__Employee_Training__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Employee Training Name (Text)

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Approved_by__c | Approved by | Lookup | Lookup → User (relationship sfy24__Approved_by__r; child relationship sfy24__Employee_Trainings__r) |
| sfy24__Date_Finished__c | Date Finished | DateTime |  |
| sfy24__Date_of_Approval__c | Date of Approval | DateTime |  |
| sfy24__Date_of_Request__c | Date of Request | DateTime |  |
| sfy24__Date_Started__c | Date Started | DateTime |  |
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Employee_Trainings__r) |
| sfy24__Status__c | Status | Picklist | restricted; values: `Open Request`, `To Start`, `Ongoing`, `Succeeded`, `Failed`, `Declined` |
| sfy24__Training__c | Training | Lookup | Lookup → sfy24__Training__c (relationship sfy24__Training__r; child relationship sfy24__Employee_Trainings__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
