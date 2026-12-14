# Training Skill (sfy24__TrainingSkill__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Skill that is obtained by employee when training is done.
- Name field: Training Skill Name (AutoNumber, format TS-{00000})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__EmployeeSkill__c | Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__EmployeeSkill__r; child relationship sfy24__TrainingEmployeeSkills__r); required |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__SkillLevel__c | Skill Level | Picklist | global value set `Skill_Level`; restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4`; help: The skill level needed to be part of the team. |
| sfy24__Training__c | Training | MasterDetail | MD → sfy24__Training__c (relationship sfy24__Training__r; child relationship sfy24__TrainingSkills__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
