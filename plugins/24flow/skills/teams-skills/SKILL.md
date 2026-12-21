---
name: teams-skills
description: Answers 24Factory questions about teams, people and skills - who is in a team, which teams an employee belongs to, team lead, employees with a skill and level, skills a team needs and who covers them (skill gaps), open or expired trainings. Use for "who is in team Assembly", "which team is Jan in", "who can weld level 3", "who else can do this job", "skill gaps of team Welding", "open trainings".
---

# 24Factory teams and skills

Team membership, skills and trainings in 24Factory. Who is available or absent is in `capacity`; hours worked in `timesheets`.

## Before you answer

Read and follow the [shared rules](../../shared/README.md). Data model: [24factory](../../shared/products/24factory/overview.md) and its [fields](../../shared/products/24factory/fields.md).

Recipes with SOQL, presentation and notes: [reference/recipes.md](reference/recipes.md). Pick the closest recipe, fill in the inputs, run it. The first line `-- fields: <objects>` in each SQL block is a maintainer comment: drop it before running.

## Rules

1. **Membership is many-to-many** through `sfy24__EmployeeTeam__c`; an employee can be in several teams. Show all of them.
2. **Skill levels are numbers**; "level 3" means level 3 or higher unless the user says "exactly".
3. **Who can replace someone** combines skills with availability: list the people with the skill here, then check availability with `capacity` recipe 1.
4. **Changing teams, skills or trainings is not possible** ([read-only.md](../../shared/read-only.md)).

## Picking a recipe

| Question | Recipe |
|---|---|
| who is in team X, which teams is X in | 1 |
| who has skill X | 2 |
| skills a team needs, skill gaps | 3 |
| open trainings | 4 |
