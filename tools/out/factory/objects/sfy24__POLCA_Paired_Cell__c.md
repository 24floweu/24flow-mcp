# Paired Team (sfy24__POLCA_Paired_Cell__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Possible Loops between teams, necessary to generate operation routings and set capacities. Inspired by Quick Response Manufacturing - POLCA (paired-cell overlapping loops of cards with authorization).
- Name field: Paired Cells Name (Text)

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__AvailableCards__c | Available Cards | Formula | formula (returns Number); precision 18, scale 2; help: The number of cards - the claimed cards. |
| sfy24__AvailableTime__c | Available Time | Formula | formula (returns Number); precision 18, scale 2; help: The time defined on the POLCA Paired Cell - the claimed time. |
| sfy24__Claimed_Cards__c | Claimed Cards | Number | precision 7, scale 2; help: The total amount of current claimed cards. |
| sfy24__Claimed_Time__c | Claimed Time (minutes) | Number | precision 18, scale 2; help: The total amount of current claimed time. |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__From__c | From | Lookup | Lookup → sfy24__Team__c (relationship sfy24__From__r; child relationship sfy24__POLCA_Paired_Cell_from__r); required; help: The team that will be processing the operation(s). |
| sfy24__NumberCards__c | Number of cards | Number | precision 5, scale 0; default `1`; help: The total amount of cards that can be claimed. |
| sfy24__Status__c | Status | Picklist | restricted; values: `Free`, `Used`; help: The status of the POLCA Paired Cell based on the capacity and claimed cards or time. |
| sfy24__Time_representing_minutes__c | Time representing (minutes) | Number | precision 5, scale 0; default `1`; help: The total amount of time that can be claimed. |
| sfy24__To__c | To | MasterDetail | MD → sfy24__Team__c (relationship sfy24__To__r; child relationship sfy24__POLCA_Paired_Cells_To__r); help: The team for which the “From” team is processing the operation(s). This team can claim the operation(s) once the “From” team is finished. |

## Child relationships

- sfy24__Operation_Routing__c.sfy24__POLCA_Paired_Cell__c (relationship `sfy24__Operation_Routing__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
