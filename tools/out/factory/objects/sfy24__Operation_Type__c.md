# Operation Type (sfy24__Operation_Type__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (13)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Description__c | Description | Html | length 5000 |
| sfy24__Duration_Type__c | Duration Type | Picklist | restricted; values: `Hours`, `Minutes`; default `Hours` |
| sfy24__Estimated_Duration__c | Estimated Duration | Number | precision 18, scale 2; default `0`; help: Default estimated duration for work order type. Take notice that Estimated duration set in Operation Type Assignment precedes this values. |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__NonTouchTimeBeforeDurationType__c | Non-Touch Before Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time (Before Touch) field. |
| sfy24__NonTouchTimeBeforeQRM__c | Non-Touch Time (Before Touch) | Number | precision 18, scale 2; help: QRM: whitespace / non-touch time before touch time. Set the time unit in the Non-Touch Time (Before Touch) Duration Type field. Values on Operation Type Assign… |
| sfy24__NonTouchTimeDurationType__c | Non-Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time field. |
| sfy24__NonTouchTimeQRM__c | Non-Touch Time | Number | precision 18, scale 2; help: QRM : whitespace / non-touch time : the time that is not working on a product. Set the time unit in the Non-Touch Time Duration Type field. Take notice that th… |
| sfy24__Record_Type_Name__c | DEPRECATED: Record Type Name | Text | length 128; help: Developers name of the required record type of the operation that will be generated. |
| sfy24__Team__c | Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__Operation_Types__r); help: The default team that must be assigned during automatic generation of operations.The team assigned in Production Order Work Type Assignment preceeds this value. |
| sfy24__TouchTimeDurationType__c | Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Touch Time field. |
| sfy24__TouchTimeQRM__c | Touch Time | Number | precision 18, scale 2; help: gray space / touch time: the time that it is working on the product. Set the time unit in the Touch Time Duration Type field. Take notice that the Touch Time v… |
| sfy24__Type__c | Type | Picklist | restricted; values: `Main`, `Sub` |

## Child relationships

- sfy24__Operation__c.sfy24__Operation_Type__c (relationship `sfy24__Operations__r`)
- sfy24__Operation_Type_Skill__c.sfy24__Operation_Type__c (relationship `sfy24__Operation_Type_Employee_Skills__r`)
- sfy24__ProductionOrderOperationTypeAssign__c.sfy24__Sub_Type__c (relationship `sfy24__ProductionOrdOperationTypeAssignmentsSub__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
