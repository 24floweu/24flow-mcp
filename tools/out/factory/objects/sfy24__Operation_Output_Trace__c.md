# Operation Output Trace (sfy24__Operation_Output_Trace__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Centralizes and organizes data related to operation outputs. Enabling easier reporting, roll-up on operation level and future integrations.
- Name field: Operation Output Trace Name (Text)

## Fields (9)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee__c | Employee | Lookup | Lookup → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Operation_Output_Traces__r); help: Lookup to the employee. |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Operation_Output_Traces__r) |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Operation_Output_Traces__r); help: Lookup to the product. |
| sfy24__Production_Order__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Operation_Output_Traces__r); help: Lookup to the production order. |
| sfy24__Quantity_Completed__c | Quantity Completed | Number | precision 18, scale 2 |
| sfy24__Start__c | Start | DateTime |  |
| sfy24__Stop__c | Stop | DateTime |  |
| sfy24__Time_Entry__c | Time Entry | Lookup | Lookup → sfy24__Time_Entry__c (relationship sfy24__Time_Entry__r; child relationship sfy24__Operation_Output_Traces__r); help: Lookup field for the related time entry. |
| sfy24__Type__c | Type | Picklist | restricted; values: `Output`, `Scrap`, `Rework` |

## Child relationships

- sfy24__SerialNumberAssignment__c.sfy24__OperationOutputTrace__c (relationship `sfy24__SerialNumberAssignments__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
