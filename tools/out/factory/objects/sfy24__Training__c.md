# Training (sfy24__Training__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Training Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Employee_Skill__c | Employee Skill | Lookup | Lookup → sfy24__Employee_Skill__c (relationship sfy24__Employee_Skill__r; child relationship sfy24__Trainings__r) |
| sfy24__New_Level__c | New Level | Picklist | restricted; values: `Level 1`, `Level 2`, `Level 3`, `Level 4` |
| sfy24__Request_Required__c | Request Required | Checkbox | default `false` |
| sfy24__Start_Level__c | Start Level | Picklist | restricted; values: `Level 0`, `Level 1`, `Level 2`, `Level 3` |

## Child relationships

- sfy24__Employee_Training__c.sfy24__Training__c (relationship `sfy24__Employee_Trainings__r`)
- sfy24__TrainingSkill__c.sfy24__Training__c (MD) (relationship `sfy24__TrainingSkills__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
