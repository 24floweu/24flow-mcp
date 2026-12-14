# Team Skill (sfy24__TeamSkill__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Skills that are required by the team.
- Name field: Number (AutoNumber, format TS-{0})

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__EmployeeSkill__c | Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__EmployeeSkill__r; child relationship sfy24__TeamEmployeeSkills__r); required |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__SkillLevel__c | Skill Level | Picklist | global value set `Skill_Level`; restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4`; help: The skill level needed to be part of the team. |
| sfy24__Team__c | Team | MasterDetail | MD → sfy24__Team__c (relationship sfy24__Team__r; child relationship sfy24__TeamSkills__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
