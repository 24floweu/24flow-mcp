# Operation Type Skill (sfy24__Operation_Type_Skill__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Number (AutoNumber, format OTES-{0000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee_Skill__c | Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__Employee_Skill__r; child relationship sfy24__Operation_Type_Employee_Skills__r) |
| sfy24__External_Id__c | External Id | Text | length 255; externalId |
| sfy24__Operation_Type__c | Operation Type | Lookup | Lookup → sfy24__Operation_Type__c (relationship sfy24__Operation_Type__r; child relationship sfy24__Operation_Type_Employee_Skills__r) |
| sfy24__SkillLevel__c | Skill Level | Picklist | global value set `Skill_Level`; restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4`; help: The skill level needed to perform the operation. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
