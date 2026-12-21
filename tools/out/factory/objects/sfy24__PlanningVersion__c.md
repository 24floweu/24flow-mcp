# Planning Version (sfy24__PlanningVersion__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Manage Planning Versions. A planning version serves as input for the planning service which will return planning allocations. These allocations can be dispersed towards Planning - operations, employees and production orders. Once the allocations for a planning version are deemed feasible, the planning version allocations can be published to their designated objects Operations, Employees and Produ…
- Name field: Version (Text)

## Fields (10)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__BaselineDate__c | Baseline Date | DateTime | required; help: The baseline date(time) from which the planning service will start to calculate/plan. This date is taken to calculate the seconds/minutes/hours (company's choi… |
| sfy24__ErrorMessage__c | Error Message | LongTextArea | length 10000; help: If the planning service/run encounters any issues, this is where the error message will be displayed. |
| sfy24__Execute__c | Execute | Checkbox | default `false`; help: Execute the planning run using the planning version parameters. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__PlanningTerminationLimit__c | Planning Termination Limit | Picklist | global value set `PlanningTerminationLimit`; restricted; values: `Short`, `Medium`, `Long`; help: The number of maximum time spent to calculate a feasible solution. (the definition of how long is set in the parameters of the planning service itself on the s… |
| sfy24__PlanningTimeUnit__c | Time Unit | Picklist | global value set `Planning_Time_Unit`; restricted; values: `min` (Minutes), `hr` (Hours), `day` (Days); required; help: Unit used to calculate allocations in the planning service from a baseline date or the planning record's predecessor. Note that the planning service will alway… |
| sfy24__PlanningWindowMonths__c | Months | Number | precision 2, scale 0; help: The time window expressed in months this planning version must take into account. Selection is on delivery date. |
| sfy24__Publish__c | Publish | Checkbox | default `false`; help: Flag to publish/confirm the planning results to the production orders and operations. IoW : by doing this you activate the planning for real. |
| sfy24__Score__c | Score | Text | length 255; help: The score obtained for this planning version within the given time. It is an indication that the best solution found is likely to be feasible, meaning it satis… |
| sfy24__Status__c | Status | Picklist | restricted; values: `Draft`, `Executing`, `Transferring`, `Transferred`, `Allocating`, `Allocated`, `Publishing`, `Published`, `Archived`, `Error`; default `Draft`; help: Draft: Planning version is prepared/ready to execute. Executing: Planning service is calculating. Transferring: Planning service is transferring results to 24F… |

## Child relationships

- sfy24__PlanningAllocationOperation__c.sfy24__PlanningVersion__c (MD) (relationship `sfy24__Planning_Allocations_Operation__r`)
- sfy24__PlanningAllocationOperationEmployee__c.sfy24__PlanningVersion__c (MD) (relationship `sfy24__PlanningAllocationsOperationEmployee__r`)
- sfy24__PlanningAllocationOperationRun__c.sfy24__PlanningVersion__c (MD) (relationship `sfy24__PlanningAllocationOperationRuns__r`)
- sfy24__PlanningAllocationProductionOrder__c.sfy24__PlanningVersion__c (MD) (relationship `sfy24__Planning_Allocations_Production_Order__r`)
- sfy24__PlanningAllocationSource__c.sfy24__PlanningVersion__c (MD) (relationship `sfy24__PlanningAllocationsSource__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
