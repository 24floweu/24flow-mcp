# Serial Number Assignment (sfy24__SerialNumberAssignment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Defines when a serial number is linked to a specific operation or production order within the manufacturing process.
- Name field: Serial Number Assignment Name (AutoNumber, format SNA-{000000000})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Asset__c | Asset | Lookup | Lookup → Asset (relationship sfy24__Asset__r; child relationship sfy24__SerialNumberAssignments__r); help: Link to the standard salesforce Asset object, if you do not wish to use the 24Flow Serial Number Object. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__InboundDeliveryLine__c | Inbound Delivery Line | Lookup | Lookup → sfy24__InboundDeliveryLine__c (relationship sfy24__InboundDeliveryLine__r; child relationship sfy24__SerialNumberAssignments__r); help: The Inbound Delivery Line from which the serial number origins. |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__SerialNumberAssignments__r) |
| sfy24__OperationOutputTrace__c | Operation Output Trace | Lookup | Lookup → sfy24__Operation_Output_Trace__c (relationship sfy24__OperationOutputTrace__r; child relationship sfy24__SerialNumberAssignments__r); help: Links this serial assignment to the Operation Output Trace that confirmed quantity for this serial. |
| sfy24__OperationProduct__c | Operation Product | Lookup | Lookup → sfy24__Operation_Product__c (relationship sfy24__OperationProduct__r; child relationship sfy24__SerialNumberAssignments__r); help: Operation product line this serial fills in the hierarchy. Empty for the unit root and manually added rows. |
| sfy24__Position__c | Position | Number | precision 10, scale 0; help: Sort order of this row within its unit. Lower values are shown first. |
| sfy24__ProductionOrder__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__SerialNumberAssignments__r) |
| sfy24__SerialNumber__c | Serial Number | Lookup | Lookup → sfy24__SerialNumber__c (relationship sfy24__SerialNumber__r; child relationship sfy24__SerialNumberAssignments__r) |
| sfy24__Unit__c | Unit | Number | precision 5, scale 0; help: Unit of the production order this serial belongs to (starts at 1). Empty if not placed yet. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
