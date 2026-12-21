# Operation Product (sfy24__Operation_Product__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format OP-{0000})

## Fields (28)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__componentPickerTileHeader__c | componentPickerTileHeader | Formula | formula (returns Text) |
| sfy24__componentPickerTileSummary__c | componentPickerTileSummary | Formula | formula (returns Text) |
| sfy24__componentPickerUnderTileHeader__c | componentPickerUnderTileHeader | Formula | formula (returns Text) |
| sfy24__componentPickerUnderTileSummary__c | componentPickerUnderTileSummary | Formula | formula (returns Text) |
| sfy24__ConsumptionProgress__c | Consumption Progress | Formula | formula (returns Text); help: Show the consumption progress using a fracture. |
| sfy24__DisplayURL__c | Display URL | Formula | formula (returns Text); help: Used to display a product using a url to an image |
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__LabelColor__c | Label Color | Formula | formula (returns Text); help: Defines the display color for the Consumption Progress field. This value is currently utilised by the Component Picker for visual formatting. |
| sfy24__Location__c | Location | Formula | formula (returns Text); help: The (storage) location that is defined on the related product. |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__Operation_Products__r); help: The operation for which this product is required. |
| sfy24__Operation_Subject__c | Operation Subject | Formula | formula (returns Text); help: The subject of the related operation. |
| sfy24__Order__c | Sequence | Number | precision 16, scale 0 |
| sfy24__Packaging__c | VP | Formula | formula (returns Text) |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__Operation_Products__r); help: The product that is required for this operation. |
| sfy24__Product_Description__c | Product Description | Formula | formula (returns Text); help: The product description that is defined on the related product. |
| sfy24__ProductAvailable__c | Product Available | DateTime | help: The availability of the product date. |
| sfy24__Production_Order__c | Production Order | MasterDetail | MD → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Operation_Products__r); help: The production order of the operation. |
| sfy24__ProductName__c | Product Name | Formula | formula (returns Text); help: The product name of the embedded product |
| sfy24__ProgressColor__c | Progress Color | Formula | formula (returns Text); help: Calculate the color based on the Quantity Consumed and the Quantity |
| sfy24__Quantity__c | Quantity | Number | precision 18, scale 2; help: The required quantity. |
| sfy24__QuantityConsumed__c | Quantity Consumed | Rollup Summary | rollup sum of sfy24__OperationInputTrace__c.sfy24__Quantity__c via sfy24__OperationInputTrace__c.sfy24__OperationProduct__c; help: The quantity of this product consumed by operators during the associated operation. |
| sfy24__Remarks__c | Remarks | TextArea |  |
| sfy24__SerialNumberProfile__c | Serial Number Profile | Lookup | Lookup → sfy24__SerialNumberProfile__c (relationship sfy24__SerialNumberProfile__r; child relationship sfy24__OperationProducts__r); help: The serial number profile for operation product. This is related to the product of the operation product. |
| sfy24__Status__c | Status | Picklist | restricted; values: `Draft`, `Assigned`, `On Order`, `In Stock`, `Picked`, `Confirmed`, `Problem`; default `Draft`; required |
| sfy24__Stock__c | Stock | Formula | formula (returns Number); precision 18, scale 0; help: The amount of available stock of the product. |
| sfy24__Stock_ok__c | Stock ok | Formula | formula (returns Checkbox); help: Enabled if the stock is greater than the required quantity. |
| sfy24__Stock_Type__c | Stock Type | Picklist | global value set `Production_Stock_Type`; restricted; values: `Floor`, `Grab`, `Kitting`, `Warehouse`; help: Indicates which process is taken to get the components. |
| sfy24__Workorder_Subject__c | Workorder Subject | Formula | formula (returns Text) |

## Child relationships

- sfy24__OperationInputTrace__c.sfy24__OperationProduct__c (MD) (relationship `sfy24__OperationInputTraces__r`)
- sfy24__SerialNumberAssignment__c.sfy24__OperationProduct__c (relationship `sfy24__SerialNumberAssignments__r`)
- sfy24__WmsProductMovement__c.sfy24__OperationProduct__c (relationship `sfy24__Product_Movements__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
