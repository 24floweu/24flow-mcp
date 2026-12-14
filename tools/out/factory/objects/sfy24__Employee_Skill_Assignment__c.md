# Employee Skill Assignment (sfy24__Employee_Skill_Assignment__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Name field: Number (AutoNumber, format ESA-{0000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee__c | Employee | MasterDetail | MD → sfy24__Employee__c (relationship sfy24__Employee__r; child relationship sfy24__Employee_Skill_Assignments__r) |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Skill__c | Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__Skill__r; child relationship sfy24__Employee_Skill_Assignments__r); required |
| sfy24__Skill_Level__c | Skill Level | Picklist | global value set `Skill_Level`; restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4`; help: You can add more skill levels to the picklist by adjusting the custom metadata type. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
