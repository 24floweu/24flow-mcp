# 24Flow Settings (sfy24__X24FlowSettings__c)

- App: factory
- Kind: Custom Setting

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__BulkPOProcessingCompleteEventEnabled__c | Bulk PO Processing Complete PE Enabled | Checkbox | default `false`; help: Enable or disable bulk PO processing complete platform event. |
| sfy24__DependencyBasedRoutingLogicEnabled__c | DEPRECATED: Dep. Based Routing Logic | Checkbox | default `false`; help: DEPRECATED: Use Routing Logic on Production Type and Production Order instead. If checked, routing generation logic based on operation dependencies will be use… |
| sfy24__Launch_Operation_Change_Event__c | Launch Operation Change Event | Checkbox | default `false`; help: Uncheck to save resources, by triggering the 'Operation Change' platform event when an operation is inserted, updated, or deleted, only when necessary. |
| sfy24__MaxQueriesForImmediateGen__c | Max Queries for Immediate Generation | Number | precision 2, scale 0; default `40`; help: Defines the safety threshold for SOQL queries during Immediate Generation of a production order hierarchy generation from production types. If the number of qu… |
| sfy24__Order_Pool_Field_Count__c | Order Pool Field Count | Number | precision 18, scale 0; default `7`; help: Number of max fields users can select on an Order Pool Setting. |
| sfy24__TeamCockpitFieldCount__c | Team Cockpit Field Count | Number | precision 18, scale 0; default `7`; help: Number of max fields users can select on a Team Cockpit Setting |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
