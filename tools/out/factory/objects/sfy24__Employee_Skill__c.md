# Employee Skill (sfy24__Employee_Skill__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Skill Name (Text)

## Fields (1)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__External_Id__c | External Id | Text | length 255; externalId |

## Child relationships

- sfy24__Employee_Skill_Assignment__c.sfy24__Skill__c (relationship `sfy24__Employee_Skill_Assignments__r`)
- sfy24__Operation_Type_Skill__c.sfy24__Employee_Skill__c (relationship `sfy24__Operation_Type_Employee_Skills__r`)
- sfy24__OperationSkill__c.sfy24__Employee_Skill__c (relationship `sfy24__Operation_Skills__r`)
- sfy24__TeamSkill__c.sfy24__EmployeeSkill__c (relationship `sfy24__TeamEmployeeSkills__r`)
- sfy24__Training__c.sfy24__Employee_Skill__c (relationship `sfy24__Trainings__r`)
- sfy24__TrainingSkill__c.sfy24__EmployeeSkill__c (relationship `sfy24__TrainingEmployeeSkills__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
