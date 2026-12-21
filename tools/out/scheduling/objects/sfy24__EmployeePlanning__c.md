# EmployeePlanning__c (sfy24__EmployeePlanning__c)

- App: scheduling
- Kind: Custom Object

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__MainType__c | Main Type | Picklist | restricted; values: `Available`, `Unavailable`; default `Available`; required; help: Main Type. |
| sfy24__Team_Equipment__c | Team Equipment | Lookup | Lookup → sfy24__TeamEquipment__c (relationship sfy24__Team_Equipment__r; child relationship sfy24__Employee_Planning__r); help: The team equipment assignment to which the employee record is assigned. Used for capacity calculation on Equipment level when leading indicator is Employee. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
