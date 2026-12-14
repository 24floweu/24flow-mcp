# Storage Location (sfy24__StorageLocation__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Represents a physical or logical location within a warehouse for storing materials.
- Name field: Storage Location Name (Text)

## Fields (7)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__LocationCode__c | Location Code | Text | length 20; help: Represents the local code or segment of this storage location. For example, in a full path like W.1.2.2.2, the Location Code would be the last segment: ‘2’. |
| sfy24__ParentStorageLocation__c | Parent Storage Location | Lookup | Lookup → sfy24__StorageLocation__c (relationship sfy24__ParentStorageLocation__r; child relationship sfy24__StorageLocations__r) |
| sfy24__PickSequence__c | Pick Sequence | Number | precision 18, scale 0; help: Lower numbers are picked first. Use to control the picking path across bins, shelves, or zones. Leave blank if location is not part of a pickable area. |
| sfy24__PutawaySequence__c | Putaway Sequence | Number | precision 18, scale 0; help: Lower numbers are used first. Helps guide putaway into the most optimal locations. Leave blank if location is not relevant for automated putaway. |
| sfy24__Type__c | Type | Picklist | restricted; values: `Aisle`, `Rack`, `Shelf`, `Bin`; help: Use this field to indicate the physical level of the location. Common values include: • Aisle – A walkable corridor • Rack – A vertical structure in an aisle •… |
| sfy24__Warehouse__c | Warehouse | Lookup | Lookup → sfy24__Warehouse__c (relationship sfy24__Warehouse__r; child relationship sfy24__StorageLocations__r); help: Select the warehouse this location belongs to. Only use this field for top-level locations that are directly linked to the warehouse. For example, if a storage… |

## Child relationships

- sfy24__LogisticUnit__c.sfy24__StorageLocation__c (relationship `sfy24__LogisticUnits__r`)
- sfy24__StorageLocation__c.sfy24__ParentStorageLocation__c (relationship `sfy24__StorageLocations__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
