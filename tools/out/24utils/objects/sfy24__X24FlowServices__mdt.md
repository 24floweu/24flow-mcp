# 24Flow Service (sfy24__X24FlowServices__mdt)

- App: 24utils
- Kind: Custom Metadata Type
- Description: Central configuration point for custom service implementations.

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ComponentPickerFilterService__c | Invocable Object Filter Service | Text | length 255; help: The filter service provides the logic for filtering when using the FiterAction invocable method. |
| sfy24__ComponentPickerOPService__c | Input Tracking Service | Text | length 255; help: The service that creates the Operation Input Trace objects. |
| sfy24__InventoryReserveJobService__c | Inventory Reserve Job Service | Text | length 255; help: Apex class name for the inventory reserve Job Manager callback (extends SyncJobService). Subscribers can override with a custom implementation. |
| sfy24__InventoryReserveStrategyService__c | Inventory Reserve Strategy Service | Text | length 255; help: Apex class name for the inventory reserve strategy service (extends X24Service). Subscribers can override with a custom implementation. |
| sfy24__InventorySearchService__c | Inventory Search Service | Text | length 255; help: Apex class name for the inventory search service (extends X24Service). Subscribers can override with a custom implementation. |
| sfy24__JobMonitorService__c | Job Monitor Service | Text | length 255; help: Class name that provides job status rows for the Job Monitor screen (implements IX24UtilsJobMonitorService). |
| sfy24__OperationOutputTrackingService__c | Output Tracking Service | Text | length 255; help: The service that creates the Operation Output Trace objects. |
| sfy24__ProductionOrderService__c | Production Order Service | Text | length 255; help: The service that controls removal of related records when production orders are deleted. |
| sfy24__SerialNumberHierarchyHooksService__c | Serial Number Hierarchy Hooks Service | Text | length 255; help: Set the Apex class that extends SerialNumberHierarchyHooks to customize production order quantity, components per unit, and serial number naming. |
| sfy24__TaskClaimStrategyService__c | Task Claim Strategy Service | Text | length 255; help: Apex class name for the task claim strategy service (extends X24Service). Subscribers can override with a custom implementation. |
| sfy24__TaskGenerateStrategyService__c | Task Generate Strategy Service | Text | length 255; help: Apex class name for the task generate strategy service (extends X24Service). Subscribers can override with a custom implementation. |
| sfy24__WorkDistributionChartService__c | Work Distribution Chart Service | Text | length 255; help: The work distribution chart service provides the logic for retrieving and managing work distribution nodes, connections and items. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
