# Serial Number Profile (sfy24__SerialNumberProfile__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: The central configuration object for serialization. It dictates if, how, and when a product or component needs to be serialized during the manufacturing process.
- Name field: Serial Number Profile Name (Text)

## Fields (2)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique; help: The external id for the serial number profile. This is used to identify the serial number profile in the external system. |
| sfy24__SerialNumberHierarchySetting__c | Serial Number Hierarchy Setting | Lookup | Lookup → sfy24__SerialNumberHierarchySetting__c (relationship sfy24__SerialNumberHierarchySetting__r; child relationship sfy24__SerialNumberProfiles__r); help: Configure hierarchy settings (editing, pagination, actions) for this serial number profile. Used as the default unless overridden by page settings. |

## Child relationships

- sfy24__Operation_Product__c.sfy24__SerialNumberProfile__c (relationship `sfy24__OperationProducts__r`)
- sfy24__ProductionOrder__c.sfy24__SerialNumberProfile__c (relationship `sfy24__ProductionOrders__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
