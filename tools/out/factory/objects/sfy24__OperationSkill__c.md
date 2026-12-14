# Operation Skill (sfy24__OperationSkill__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: ReadWrite)
- Name field: Number (AutoNumber, format OS-{0000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee_Skill__c | Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__Employee_Skill__r; child relationship sfy24__Operation_Skills__r); required |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__Operation__c | Operation | Lookup | Lookup → sfy24__Operation__c (relationship sfy24__Operation__r; child relationship sfy24__OperationSkills__r) |
| sfy24__SkillLevel__c | Skill Level | Picklist | global value set `Skill_Level`; restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4`; help: The skill level needed to perform the operation. |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
