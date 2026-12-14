# Spool (sfy24__Spool__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Spool Name (AutoNumber, format SPOOL-{0000})

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AgentName__c | Agent Name | Text | length 255 |
| sfy24__Completed__c | Completed | Checkbox | default `false` |
| sfy24__ContentType__c | Content Type | Text | length 255; required |
| sfy24__ContentVersionId__c | ContentVersionId | Text | length 80 |
| sfy24__DeleteContentAfterPrint__c | Delete Content After Print | Checkbox | default `false` |
| sfy24__Payload__c | Payload | LongTextArea | length 131072; help: Base64 encoded payload |
| sfy24__Record_Id__c | Record Id | Text | length 255 |
| sfy24__Source__c | Source | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
