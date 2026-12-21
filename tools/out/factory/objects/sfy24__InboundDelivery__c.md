# Inbound Delivery (sfy24__InboundDelivery__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: ReadWrite)
- Description: An Inbound Delivery is a document that represents a notification from a vendor about an impending arrival of goods. It serves as the central object for managing and tracking the "putaway" process within a site.
- Name field: Inbound delivery Name (Text)

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ActualGoodsReceiptDate__c | Actual GR Date | DateTime | help: In an Inbound Delivery, the actual Delivery Date represents the specific moment the goods are actually delivered on the site and placed in stock |
| sfy24__DeliveryDate__c | Delivery Date | DateTime | help: In an Inbound Delivery, the Delivery Date represents the specific moment the goods are expected to arrive at your site. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The Id used in the source system. |
| sfy24__InboundDeliveryStatus__c | Status | Picklist | restricted; values: `New`, `Released`, `In_Progress` (In Progress), `Done`; help: Keep track where the shipment sits in the receiving lifecycle. |
| sfy24__NetWeight__c | Net Weight | Number | precision 18, scale 2; help: The total weight of the goods alone, excluding packaging. |
| sfy24__NetWeightUoMExt__c | Net Weight UoM (ext.) | Text | length 255; help: The Unit Of Measurement of the Net weight as defined in the external system. |
| sfy24__Supplier__c | Supplier | Lookup | Lookup → Account (relationship sfy24__Supplier__r; child relationship sfy24__InboundDeliveries__r); help: The supplier that is linked to the inbound delivery document. |
| sfy24__SupplierReference__c | Supplier Reference | Text | length 255; help: The Supplier Reference is an alphanumeric code assigned by the vendor to a specific shipment. Note that it is also possible to assign a specific reference on l… |
| sfy24__TotalWeight__c | Total Weight | Number | precision 18, scale 2; help: The Total Weight represents the combined weight of all line items included in the shipment, plus the weight of any packaging materials (if Handling Units are u… |
| sfy24__TotalWeightUoMExt__c | Total Weight UoM (ext.) | Text | length 255; help: The Unit Of Measurement as set in the external system. |

## Child relationships

- sfy24__InboundDeliveryLine__c.sfy24__InboundDelivery__c (MD) (relationship `sfy24__InboundDeliveryLines__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
