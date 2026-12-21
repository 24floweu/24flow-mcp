# Inbound Delivery Line (sfy24__InboundDeliveryLine__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: An Inbound Delivery Line Item is the granular level of the inbound delivery document that specifies exactly what and how much is being received. While the header handles "where and when," the line item handles the physical material data.
- Name field: Inbound Delivery Line Name (Text)

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Batch__c | Batch | Lookup | Lookup → sfy24__Batch__c (relationship sfy24__Batch__r; child relationship sfy24__InboundDeliveryLines__r); help: The unique identifier for the material within your system. |
| sfy24__DeliveryQuantity__c | Delivery Qty. | Number | precision 18, scale 2; help: In an Inbound Delivery, the Delivery Quantity is the actual amount of material that the vendor has shipped and is currently arriving at your site. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The Id used in the source system. |
| sfy24__InboundDelivery__c | Inbound Delivery | MasterDetail | MD → sfy24__InboundDelivery__c (relationship sfy24__InboundDelivery__r; child relationship sfy24__InboundDeliveryLines__r); help: Links the Inbound Delivery Line to its overarching Inbound Delivery (Master). |
| sfy24__InboundDeliveryLineStatus__c | Status | Picklist | restricted; values: `New`, `Released`, `InProgress` (In Progress), `Done`; help: Keep track where the shipment item sits in the receiving lifecycle. |
| sfy24__Product__c | Product | Lookup | Lookup → Product2 (relationship sfy24__Product__r; child relationship sfy24__InboundDeliveryLines__r); help: The product that will be received. |
| sfy24__PurchaseOrderQuantity__c | Purchase Order Qty. | Number | precision 18, scale 2; help: In an Inbound Delivery, the Purchase Order Quantity is the amount of material that you asked for at the vendor. |
| sfy24__PutawayQuantity__c | Putaway Qty. | Number | precision 18, scale 2; help: In an Inbound Delivery, the Putaway Quantity is the amount actually found in the truck and placed on the shelf. |
| sfy24__ReceivedQuantity__c | Received Qty. | Number | precision 18, scale 2; help: In an Inbound Delivery, the Received Quantity is the amount actually found in the truck and was received in a temporary zone before putting it away. |
| sfy24__ReferenceDocument__c | Reference Document | Text | length 255; help: The Reference Document at the line-item level is the specific source document that authorised the delivery. In the vast majority of cases, this is the Purchase… |
| sfy24__ReferenceDocumentItem__c | Reference Item | Text | length 255; help: The Reference Document Item is the specific line number within the source document (like a Purchase Order) that corresponds to the delivery line you are curren… |
| sfy24__UoMExternal__c | Unit Of Measurement (ext.) | Text | length 255; help: The Unit Of Measurement value as entered in the external system. |

## Child relationships

- sfy24__SerialNumberAssignment__c.sfy24__InboundDeliveryLine__c (relationship `sfy24__SerialNumberAssignments__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
