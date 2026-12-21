# Release Info (sfy24__Release_Info__c)

- App: 24utils
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Info of releases to upgrade to
- Name field: Release Info Name (Text)

## Fields (5)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Completed__c | Completed | Checkbox | default `false` |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__InstalledVersion__c | Installed Version | Text | length 20 |
| sfy24__PackageName__c | Package Name | Text | length 200 |
| sfy24__Type__c | Type | Picklist | restricted; values: `MARK_COMPLETED`, `INSTALL`; required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
