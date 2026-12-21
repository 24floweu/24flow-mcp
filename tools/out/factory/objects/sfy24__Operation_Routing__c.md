# Operation Routing (sfy24__Operation_Routing__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Name (Text)

## Fields (27)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__canClaimCapacity__c | Can claim capacity | Formula | formula (returns Checkbox); help: Flagged when all From Team operations are released, capacity is available (cards or time) and the operation routing is not claimed yet. |
| sfy24__canReleaseCapacity__c | Can release capacity | Formula | formula (returns Checkbox); help: The operation routing can release capacity if all the work in the from team is done and the status is claimed. |
| sfy24__Disable_Claim_Button__c | Disable Claim Button | Checkbox | default `false`; help: Check this box to hide the Claim button. When unchecked, the button's visibility is controlled by can claim condition. |
| sfy24__Disable_Release_Button__c | Disable Release Button | Checkbox | default `false` |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__From__c | From | Lookup | Lookup → sfy24__Team__c (relationship sfy24__From__r; child relationship sfy24__Operation_Routing_From__r); required; help: The team that will be processing the operation(s). |
| sfy24__isWorkFromTeamFinished__c | Work From Team finished | Checkbox | default `false`; help: All operations for the from team is done. |
| sfy24__isWorkFromTeamReleased__c | Work From Team released | Checkbox | default `false`; help: All work of the from team is released. |
| sfy24__Level__c | Level | Number | precision 18, scale 0 |
| sfy24__Polca_Cards_Required__c | Polca Cards Required | Number | precision 5, scale 0; default `0`; help: Number of cards that this flow will take from the Next Team. |
| sfy24__POLCA_Paired_Cell__c | Paired Team | Lookup | Lookup → sfy24__POLCA_Paired_Cell__c (relationship sfy24__POLCA_Paired_Cell__r; child relationship sfy24__Operation_Routing__r); help: The relevant Paired Team. On the Paired Team the amount of cards or time that can be used in work in progress between the “From” and “To” team is defined. You… |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__Operation_Routing__c (relationship sfy24__Predecessor__r; child relationship sfy24__Operation_Routing_Predecessor__r); help: Predecessor Operation Routing |
| sfy24__ProductionOrder__c | Production Order | MasterDetail | MD → sfy24__ProductionOrder__c (relationship sfy24__ProductionOrder__r; child relationship sfy24__Operation_Routing__r); help: The production order for which this operation routing is relevant. |
| sfy24__Sequence__c | Sequence | Number | precision 5, scale 0; required; default `10`; help: The sequence displays the order of the operation routings. |
| sfy24__Status__c | Status | Picklist | global value set `Operation_Routing_Status`; restricted; values: `INIT`, `EXPECTED`, `INBUFFER`, `INPROCESS`, `DONE`; help: The status of the operation routing. This field value can be used for displaying the operations in the team overview pages. You can configure which statuses sh… |
| sfy24__Team_Color_From__c | Team Color From | Formula | formula (returns Text); help: The color of the “From” Team. This is set on the team record. |
| sfy24__Team_Color_To__c | Team Color To | Formula | formula (returns Text); help: The color of the “To” Team. This is set on the team record. |
| sfy24__Team_Name_From__c | Team Name From | Formula | formula (returns Text); help: The name of the “From” Team. This is set on the team record. |
| sfy24__Team_Name_To__c | Team Name To | Formula | formula (returns Text); help: The name of the “To” Team. This is set on the team record. |
| sfy24__TeamDevNameFrom__c | Team Developer Name From | Formula | formula (returns Text) |
| sfy24__TeamDevNameTo__c | Team Developer Name To | Formula | formula (returns Text) |
| sfy24__TeamTextColorFrom__c | Team Text Color From | Formula | formula (returns Text); help: The color of the “From” Team. This is set on the team record. |
| sfy24__TeamTextColorTo__c | Team Color To | Formula | formula (returns Text); help: The color of the “To” Team. This is set on the team record. |
| sfy24__TeamviewerName__c | Team Cockpit Name | Formula | formula (returns Text); help: Concat of different field values: Name of the production order + “From” team name + “To” team name. |
| sfy24__Time_Required_From_To_Min__c | Time Required From To (minutes) | Number | precision 18, scale 2; default `0`; help: Capacity/Time that this flow will take from the Next Team. |
| sfy24__To__c | To | Lookup | Lookup → sfy24__Team__c (relationship sfy24__To__r; child relationship sfy24__Operation_Routing_To__r); help: The team for which the “From” team is processing the operation(s). This team can claim the operation(s) once the “From” team is finished. |
| sfy24__WIP_Control_System__c | WIP Control System | Formula | formula (returns Text); help: WIP control system that will be used. This is set from the production order type. |

## Child relationships

- sfy24__Operation__c.sfy24__Operation_Routing__c (relationship `sfy24__Operations__r`)
- sfy24__Operation_Routing__c.sfy24__Predecessor__c (relationship `sfy24__Operation_Routing_Predecessor__r`)
- sfy24__OperationRoutingDependency__c.sfy24__FromOperationRouting__c (relationship `sfy24__FromOperation_Routing_Dependencies__r`)
- sfy24__OperationRoutingDependency__c.sfy24__ToOperationRouting__c (relationship `sfy24__ToOperation_Routing_Dependencies__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

- PolcaTeamView
