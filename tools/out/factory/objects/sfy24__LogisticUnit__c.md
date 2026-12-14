# Logistic Unit (sfy24__LogisticUnit__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Logistic unit represents a physical unit used to group and handle goods within a warehouse or supply chain. It represents a container of items, for example: • A box containing multiple SKUs • A pallet containing several boxes • A container with several pallets
- Name field: Logistic Unit Name (Text)

## Fields (3)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__ParentLogisticUnit__c | Parent Logistic Unit | Lookup | Lookup → sfy24__LogisticUnit__c (relationship sfy24__ParentLogisticUnit__r; child relationship sfy24__LogisticUnits__r) |
| sfy24__StorageLocation__c | Storage Location | Lookup | Lookup → sfy24__StorageLocation__c (relationship sfy24__StorageLocation__r; child relationship sfy24__LogisticUnits__r); help: Indicates the current storage location (e.g., bin, shelf, staging area) of the logistic unit. Update this field to reflect inventory movements within the wareh… |

## Child relationships

- sfy24__LogisticUnit__c.sfy24__ParentLogisticUnit__c (relationship `sfy24__LogisticUnits__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
