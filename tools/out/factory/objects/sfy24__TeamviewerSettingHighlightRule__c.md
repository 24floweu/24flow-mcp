# Teamviewer Setting Highlight Rule (sfy24__TeamviewerSettingHighlightRule__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Highlight Rule Name (Text)

## Fields (8)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ApplyTo__c | Apply To | Picklist | restricted; values: `row` (Row), `cell` (Cell); default `row` |
| sfy24__ColorType__c | Color Type | Picklist | restricted; values: `background` (Background), `text` (Text), `border` (Border); default `background` |
| sfy24__ColorValue__c | Color Value | Text | length 255 |
| sfy24__FilterInfo__c | Filter Info | LongTextArea | length 32768 |
| sfy24__HighlightField__c | HighlightField | Text | length 255 |
| sfy24__Priority__c | Priority | Number | precision 18, scale 0 |
| sfy24__RuleLevel__c | Rule Level | Text | length 255 |
| sfy24__Teamviewer_Setting__c | Teamviewer Setting | Lookup | Lookup → sfy24__TeamviewerSetting__c (relationship sfy24__Teamviewer_Setting__r; child relationship sfy24__Teamviewer_Setting_Highlight_Rules__r) |

## Child relationships

(none)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
