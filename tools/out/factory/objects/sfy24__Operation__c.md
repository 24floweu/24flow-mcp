# Operation (sfy24__Operation__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (AutoNumber, format {0000})

## Fields (60)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Operations__r) |
| sfy24__ActualEndDateTime__c | Actual End DT | DateTime | help: Filled automatically when the operation is completed. |
| sfy24__ActualStartDateTime__c | Actual Start DT | DateTime | help: Filled automatically when the operation starts. |
| sfy24__Contact__c | Contact | Lookup | Lookup → Contact (relationship sfy24__Contact__r; child relationship sfy24__Operations__r) |
| sfy24__Delivery_Date__c | Delivery Date | Formula | formula (returns Date); help: Delivery date of the production order. |
| sfy24__Description__c | Description | Html | length 32000 |
| sfy24__Duration__c | Duration | Number | precision 18, scale 2; help: The effective duration of the operation. Value can be filled in by, for example summing up the time entries for the particular operation. The time unit (Hours… |
| sfy24__Duration_Type__c | Duration Type | Picklist | restricted; values: `Hours`, `Minutes`; help: The time unit for the duration value. |
| sfy24__End_Date__c | Planned End Date | DateTime | help: The planned end date of the operation. |
| sfy24__Estimated_Duration__c | Estimated Duration | Number | precision 18, scale 2; help: Estimated time required to finish the operation. The time unit (Hours or Minutes) is set in field Duration Type. |
| sfy24__Execute_Planning__c | Execute Planning | Checkbox | default `false`; help: Set when you want to trigger planning logic (e.g via process builder / invocable method). This field is set via the app Project Work Order Edit when pressing t… |
| sfy24__External_Id__c | External Id | Text | length 255; externalId; unique |
| sfy24__Generation_Mode_Production_Order__c | Generation Mode Production Order | Formula | formula (returns Text); help: Generation Mode set in the production order. This field is used to determine if certain operation data (like skills, products) is loaded immediately after oper… |
| sfy24__GenOpRoutingPerOperation__c | Gen Routing Per Operation | Formula | formula (returns Checkbox) |
| sfy24__Icon__c | Icon | TextArea |  |
| sfy24__Is_Closed__c | Is Closed | Checkbox | default `false` |
| sfy24__Is_Finished__c | Is Finished | Checkbox | default `false`; help: Production work is fnished (>< closed : everything, also administration is finished). Set the flag depending on your status via process builder / flow. When PO… |
| sfy24__Is_Released__c | Is Released | Checkbox | default `false`; help: Work is ready to start. Set automatically when project is released. |
| sfy24__isPredecessorFromSequence__c | Set Predecessor from sequence | Checkbox | default `false`; help: Flag this in case operations predecessor field must be set depending on the given Sequence number. This flag is set from the Production Type when maintained. |
| sfy24__LabelColor__c | Label Color | Formula | formula (returns Text); help: Defines the display color for the Product Progress field. This value is currently utilised by the Output Tracking Component for visual formatting. |
| sfy24__Lead_Time__c | Lead Time | Number | precision 18, scale 2; help: Use this field to calculate the lead time manually. Can be : Time between start - and enddate. Result from calculation of end-date from start date and estimate… |
| sfy24__LeadTimeQRM_Formula__c | Lead Time QRM | Formula | formula (returns Number); precision 18, scale 2; help: Ceiled summation in minutes of Touch - and Non-Touch Time. |
| sfy24__NonTouchTimeBeforeDurationType__c | Non-Touch (Before Touch) Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time (Before Touch) field. |
| sfy24__NonTouchTimeBeforeQRM__c | Non-Touch Time (Before Touch) | Number | precision 18, scale 2; help: QRM: whitespace / non-touch time before touch time on this operation. Set the time unit in the Non-Touch Time (Before Touch) Duration Type field. |
| sfy24__NonTouchTimeBeforeQrmMinutes__c | Non-Touch Time (Before Touch) Minutes | Formula | formula (returns Number); precision 18, scale 0; help: Ceiled summation in minutes of Non-Touch Time (Before Touch). |
| sfy24__NonTouchTimeDurationType__c | Non-Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Non-Touch Time field. |
| sfy24__NonTouchTimeQRM__c | Non-Touch Time | Number | precision 18, scale 2; help: QRM : whitespace / non-touch time => the time that is not working on a product. Set the time unit in the None-Touch Time Duration Type field. |
| sfy24__NonTouchTimeQrmMinutes__c | Non-Touch Time Minutes | Formula | formula (returns Number); precision 18, scale 0; help: Ceiled summation in minutes of Non-Touch Time. |
| sfy24__Operation_Routing__c | Operation Routing | Lookup | Lookup → sfy24__Operation_Routing__c (relationship sfy24__Operation_Routing__r; child relationship sfy24__Operations__r); help: Link to the relevant operation routing. In the routing the control WIP mechanism is applied and decided if the operations can or can’t be claimed. |
| sfy24__Operation_Type__c | Operation Type | Lookup | Lookup → sfy24__Operation_Type__c (relationship sfy24__Operation_Type__r; child relationship sfy24__Operations__r); help: Link to the relevant operation type. The operation type can be used to define a general estimated duration for the type of operation, as well as the required s… |
| sfy24__OperationOutputProductImage__c | Operation Output Product Image | Formula | formula (returns Text); help: Returns either the configured image URL or the static resource path for the default 'No Image' placeholder. |
| sfy24__OperationOutputProductName__c | Operation Output Product Name | Formula | formula (returns Text); help: The name of the product being manufactured. |
| sfy24__Percentage_completion__c | Percentage completion | Percent | precision 3, scale 0; default `0`; help: For Progress stops, taken from the latest stop Time Entry %. When 100% or more, finished rules may mark the Operation finished if Set Is Finished Operation is… |
| sfy24__Predecessor__c | Predecessor | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Predecessor__r; child relationship sfy24__Predecessor_Operations__r); help: The previous operation. |
| sfy24__Predecessor_Production_Order__c | Predecessor Production Order | Formula | formula (returns Text); help: The production order that is linked to the previous operation. Relevant if the previous operation has a distinct production order. |
| sfy24__Predecessor_Subject__c | Predecessor Subject | Formula | formula (returns Text); help: The subject of the previous operation. |
| sfy24__Production_Oper_Type_Assign_Predecessor__c | Production Oper Type Assign Predecessor | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__Production_Oper_Type_Assign_Predecessor__r; child relationship sfy24__Operations__r) |
| sfy24__Production_Operation_Type_Assignment__c | Production Operation Type Assignment | Lookup | Lookup → sfy24__ProductionOrderOperationTypeAssign__c (relationship sfy24__Production_Operation_Type_Assignment__r; child relationship sfy24__OperationsAssignment__r) |
| sfy24__Production_Order__c | Production Order | Lookup | Lookup → sfy24__ProductionOrder__c (relationship sfy24__Production_Order__r; child relationship sfy24__Operations__r); help: The production order for which this operation has to be fulfilled. |
| sfy24__Production_Order_Type_Method__c | Production Order Type Method | Formula | formula (returns Text) |
| sfy24__ProductProgress__c | Product Progress | Formula | formula (returns Text); help: Shows the product creation progress using a fracture. |
| sfy24__ProgressColor__c | Progress Color | Formula | formula (returns Text); help: Calculate the color based on the Quantity Completed and the Quantity Required. |
| sfy24__Quantity_Completed__c | Quantity Completed | Number | precision 18, scale 2; default `0`; help: Set from the timeregistration app. When quantity completed = quantity required an operation confirmation event is issued. |
| sfy24__Quantity_Required__c | Quantity Required | Formula | formula (returns Number); precision 18, scale 2; help: The required quantity of the production order. |
| sfy24__QuantityConfirmed__c | Quantity Confirmed | Rollup Summary | rollup sum of sfy24__Operation_Output_Trace__c.sfy24__Quantity_Completed__c via sfy24__Operation_Output_Trace__c.sfy24__Operation__c; help: This value is calculated using the Quantity on Operation Output Traces. |
| sfy24__QuantityOutput__c | Quantity Output | Rollup Summary | rollup sum of sfy24__Operation_Output_Trace__c.sfy24__Quantity_Completed__c via sfy24__Operation_Output_Trace__c.sfy24__Operation__c; help: The quantity of products classified as Output. |
| sfy24__QuantityRework__c | Quantity Rework | Rollup Summary | rollup sum of sfy24__Operation_Output_Trace__c.sfy24__Quantity_Completed__c via sfy24__Operation_Output_Trace__c.sfy24__Operation__c; help: The quantity of products classified as Rework. |
| sfy24__QuantityScrap__c | Quantity Scrap | Rollup Summary | rollup sum of sfy24__Operation_Output_Trace__c.sfy24__Quantity_Completed__c via sfy24__Operation_Output_Trace__c.sfy24__Operation__c; help: The quantity of products classified as Scrap. |
| sfy24__Sequence__c | Sequence | Number | precision 4, scale 0; default `10`; help: Sorting sequence of the operation. This is just to visualize/operations in lists. (the execution sequence is determined by the predecessor field) |
| sfy24__SimultaneousResources__c | # Simultaneous Resources | Number | precision 3, scale 0; help: The number of resources that are working simultaneous on this operation. |
| sfy24__Start_Date__c | Planned Start Date | DateTime | help: The planned start date of the operation. |
| sfy24__Status__c | Status | Picklist | restricted; values: `New`, `In Progress`, `On Hold`, `Completed`, `Closed`, `Cannot Complete`, `Canceled`; default `New`; help: The status of the operation. |
| sfy24__Status_Category__c | Status Category | Picklist | restricted; values: `New`, `InProgress`, `OnHold`, `Completed`, `Closed`, `None`, `CannotComplete`, `Canceled`; default `New` |
| sfy24__Subject__c | Subject | Text | length 255; help: The subject of the operation. |
| sfy24__Team__c | Team | Lookup | Lookup → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__Operations__r); help: The team that will process this operation. |
| sfy24__ThroughputTimeMinutes__c | Throughput Time Minutes | Number | precision 18, scale 0; help: Throughput time in minutes between start and end of the operation, including non-working time. |
| sfy24__TouchTimeDurationType__c | Touch Time Duration Type | Picklist | global value set `Duration_Type`; restricted; values: `Months`, `Days`, `Hours`, `Minutes`, `Seconds`, `Hours/Item`, `Minutes/Item`, `Seconds/Item`, `Items/Hour`, `Items/Minute`, `Items/Second`; help: The time unit for the Touch Time field. |
| sfy24__TouchTimeQRM__c | Touch Time | Number | precision 18, scale 2; help: gray space / touch time: the time that it is working on the product. Set the time unit in the Touch Time Duration Type field. |
| sfy24__TouchTimeQrmMinutes__c | Touch Time Minutes | Formula | formula (returns Number); precision 18, scale 0; help: Ceiled summation in minutes of Touch Time. |
| sfy24__WIP_Control_System__c | WIP Control System | Formula | formula (returns Text); help: The WIP control system that is applied to this operation. |

## Child relationships

- sfy24__Batch__c.sfy24__Operation__c (relationship `sfy24__Batches__r`)
- sfy24__Equipment_Assignment__c.sfy24__Operation__c (relationship `sfy24__EquipmentAssignments__r`)
- sfy24__Incident__c.sfy24__Operation__c (relationship `sfy24__OperationIncidents__r`)
- sfy24__Operation__c.sfy24__Predecessor__c (relationship `sfy24__Predecessor_Operations__r`)
- sfy24__Operation_Employee__c.sfy24__Operation__c (relationship `sfy24__Operation_Employees__r`)
- sfy24__Operation_Output_Trace__c.sfy24__Operation__c (MD) (relationship `sfy24__Operation_Output_Traces__r`)
- sfy24__Operation_Product__c.sfy24__Operation__c (relationship `sfy24__Operation_Products__r`)
- sfy24__OperationDependency__c.sfy24__FromOperation__c (relationship `sfy24__FromOperation_Dependencies__r`)
- sfy24__OperationDependency__c.sfy24__ToOperation__c (relationship `sfy24__ToOperation_Dependencies__r`)
- sfy24__OperationInputTrace__c.sfy24__Operation__c (relationship `sfy24__OperationInputTraces__r`)
- sfy24__OperationRun__c.sfy24__Operation__c (MD) (relationship `sfy24__OperationRuns__r`)
- sfy24__OperationScrap__c.sfy24__Operation__c (relationship `sfy24__OperationScraps__r`)
- sfy24__OperationSkill__c.sfy24__Operation__c (relationship `sfy24__OperationSkills__r`)
- sfy24__PlanningAllocationOperation__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationsOperation__r`)
- sfy24__PlanningAllocationOperationEmployee__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationsOperationEmployee__r`)
- sfy24__PlanningAllocationOperationRun__c.sfy24__Operation__c (MD) (relationship `sfy24__PlanningAllocationOperationRuns__r`)
- sfy24__ProductionOrder__c.sfy24__Schedule_From_Operation__c (relationship `sfy24__Production_Orders__r`)
- sfy24__SchedMtoOperationCapa__c.sfy24__Operation__c (MD) (relationship `sfy24__OperationCapacityCalculations__r`)
- sfy24__SerialNumberAssignment__c.sfy24__Operation__c (relationship `sfy24__SerialNumberAssignments__r`)
- sfy24__Time_Entry__c.sfy24__Operation__c (relationship `sfy24__Time_Entries__r`)
- sfy24__WmsProductMovement__c.sfy24__Operation__c (relationship `sfy24__Product_Movements__r`)

## Validation rules

- Example_In_Process_When_ProdOrd_Released (inactive): The production order is still in status New. You cannot start yet.
- Example_Predecessor_not_finished (inactive): Predecessor operation not finished yet.

## Record types

- Digital_Factory_Default

## Field sets

- PolcaTeamView
- ProductionOrderOperationEdit
