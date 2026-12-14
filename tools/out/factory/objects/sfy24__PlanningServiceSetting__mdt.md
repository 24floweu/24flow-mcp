# Planning Service Setting (sfy24__PlanningServiceSetting__mdt)

- App: factory
- Kind: Custom Metadata Type
- Description: Default settings for the 24flow planning service.

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__DefaultTerminationLimit__c | Default Termination Limit | Picklist | restricted; values: `Short`, `Medium`, `Long`; default `Short`; help: The maximum amount of time spent to calculate. The time definition is set on the parameters of the service on the server per type e.g. Short 10 min, Medium 2 h… |
| sfy24__DefaultTimeUnit__c | Default Time Unit | Picklist | restricted; values: `min`, `hr`, `day`; default `hr` |
| sfy24__DefaultTimeWindow__c | Default Time Window Months | Number | precision 2, scale 0; default `3`; help: The default time window expressed in months to select production orders from delivery date. |
| sfy24__Planning_Service_QA_Endpoint__c | Planning Service QA Endpoint | Text | length 255; help: The endpoint of the planning webservice for quality assurance. Add the correct callout string refering to the named credential. e.g. :callout:X24VAPI/projectJo… |
| sfy24__ProductionEndpoint__c | Service Production Endpoint | Text | length 255; default `'callout:X24VAPI/projectJobScheduling'`; help: The general or default endpoint of the planning webservice if you do not want to use short/medium/long or when no spent limit period is given as parameter when… |
| sfy24__ProductionEndpointLong__c | Service Production Endpoint Long | Text | length 255; help: The endpoint of the planning webservice for long runs. In the service definition parameter a spent time limit is added. At the moment this is set to 8 hours. A… |
| sfy24__ProductionEndpointMedium__c | Service Production Endpoint Medium | Text | length 255; help: The endpoint of the planning webservice for medium runs. In the service definition parameter a spent time limit is added. At the moment this is set to 2 hours.… |
| sfy24__ProductionEndpointShort__c | Service Production Endpoint Short | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
