# Operation Capacity Calculation (sfy24__SchedMtoOperationCapa__c)

- App: scheduling
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: The link between Operation and the capacity records from either Team or Equipment. For team there can be multiple records as it is possible to add up to 3 teams in one Operation.
- Name field: Number (AutoNumber, format OCC-{0})

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Equipment_Capacity__c | Equipment Capacity | Lookup | Lookup → sfy24__SchedMtoEquipmentCapacity__c (relationship sfy24__Equipment_Capacity__r; child relationship sfy24__OperationCapacityCalculations__r) |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operation__c | Operation | MasterDetail | MD → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationCapacityCalculations__r) |
| sfy24__Operation_End__c | Operation End | Formula | formula (returns DateTime) |
| sfy24__Operation_Run_End__c | Operation Run End | Formula | formula (returns DateTime) |
| sfy24__Operation_Run_Start__c | Operation Run Start | Formula | formula (returns DateTime) |
| sfy24__Operation_Start__c | Operation Start | Formula | formula (returns DateTime) |
| sfy24__OperationRun__c | Operation Run | Lookup | Lookup → sfy24__OperationRun__c (relationship sfy24__OperationRun__r; child relationship sfy24__OperationCapacityCalculations__r) |
| sfy24__RequiredCapacity__c | Required Capacity | Number | precision 18, scale 0; help: Time required for the operation scheduled in the given window. |
| sfy24__Team_Capacity__c | Team Capacity | Lookup | Lookup → sfy24__SchedMtoTeamCapacity__c (relationship sfy24__Team_Capacity__r; child relationship sfy24__OperationCapacityCalculations__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
