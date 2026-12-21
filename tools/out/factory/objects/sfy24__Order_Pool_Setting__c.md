# Order Pool Setting (sfy24__Order_Pool_Setting__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Name (Text)

## Fields (23)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Enable_Infinitive_Scroll__c | Enable Infinitive Scroll | Checkbox | default `false` |
| sfy24__ExpandByDefault__c | Expand Child Production Order By Default | Checkbox | default `false` |
| sfy24__External_Id__c | Developer Name | Text | length 255; externalId |
| sfy24__Fields_to_Display2__c | Fields to Display | LongTextArea | length 5000; help: Data of the selected fields is shown in Order Pool |
| sfy24__Fields_to_Search2__c | Fields to Search | LongTextArea | length 5000; help: User can search on the selected fields in Order Pool. |
| sfy24__Fields_to_Sort2__c | Fields to Sort | LongTextArea | length 5000; help: Enables sort function for the selected fields in Order Pool. |
| sfy24__JSONFilter__c | JSONFilter | LongTextArea | length 32768 |
| sfy24__Load_Quantity__c | Load Quantity | Number | precision 3, scale 0 |
| sfy24__MaterialAvailabilityFilter__c | Material Availability Filter | LongTextArea | length 32768; help: JSON filter limiting which related records are loaded in the Material Availability popup. |
| sfy24__MaterialAvailabilityInStockFilter__c | Material Availability In-Stock Filter | LongTextArea | length 32768; help: JSON filter on the related object. A related record matching it counts as in stock. Blank on Operation Products falls back to Statuses In Stock. |
| sfy24__MaterialAvailabilityObject__c | Material Availability Object | Text | length 255; help: Related object API name for Material Availability popup fields and filter. Blank defaults to Operation Product. |
| sfy24__MaterialAvailabilityRelationship__c | Material Availability Relationship | Text | length 255; help: Child relationship on Production Order used for Material Availability. Blank defaults to Operation Products. |
| sfy24__MaterialAvailabilityTitle__c | Material Availability Title | Text | length 255; help: Title shown in the Material Availability popup header. Defaults to the related object relationship label. |
| sfy24__Operation_Product_Columns_to_Display2__c | Operation Product Columns to Display | LongTextArea | length 5000; help: Data for the selected fields is shown under Material Availability in Order Pool. |
| sfy24__Order_Pool_Title__c | Order Pool Title | Text | length 255; help: This is the title of the Order Pool component. |
| sfy24__RelationshipPathSingleLabelOnly__c | Relationship Path Single Label Only | Checkbox | default `false`; help: When checked, relationship path column headers show only the field label (e.g. Name). When unchecked, the related object labels are included (e.g. Created By ›… |
| sfy24__Release_Button_Location__c | Release Button Location | Text | length 255 |
| sfy24__Select_Main_Production_Order__c | Select Main Production Order | Checkbox | default `false`; help: Selecting all sub production orders will also select the main production order. |
| sfy24__Select_Sub_Production_Orders__c | Select Sub Production Orders | Checkbox | default `false`; help: Selecting the main production order will also select all the sub production orders. |
| sfy24__Show_Material_Availability__c | Show Material Availability | Checkbox | default `false` |
| sfy24__Show_Release_Lateness__c | Show Release Lateness | Checkbox | default `false` |
| sfy24__Show_Sub_Production_Orders__c | Show Sub Production Orders | Checkbox | default `false` |
| sfy24__Statuses_In_Stock__c | Statuses In Stock | Text | length 255 |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
