# TimeRegistration (sfy24__TimeRegistration__e)

- App: factory
- Kind: Platform Event
- Description: Launched when a timeregistration has been start/stop

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__action__c | action | Text | length 6; required; help: start/stop |
| sfy24__confirm__c | confirm | Checkbox | default `false` |
| sfy24__employeeId__c | employeeId | Text | length 18; required |
| sfy24__operationId__c | operationId | Text | length 18; required |
| sfy24__projectId__c | projectId | Text | length 18 |
| sfy24__timeActivityId__c | timeActivityId | Text | length 128 |
| sfy24__timeActivityName__c | Time Activity Name | Text | length 128 |
| sfy24__timeRegistrationId__c | timeRegistrationId | Text | length 18; required |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
