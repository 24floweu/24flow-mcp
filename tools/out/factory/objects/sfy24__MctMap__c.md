# MCT Map (FTMS) (sfy24__MctMap__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Description: Manufacturing Critical-path Time (MCT) Mapping - Focused Target Market Segment (FTMS)
- Name field: Name (Text)

## Fields (4)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__FilterInfo__c | Filter FTMS | LongTextArea | length 32768; help: Define the Focused Target Market Segment (FTMS) here. (determine the records that must be taken into account for this MCT Map) |
| sfy24__MainObjectName__c | Object Name | Text | length 255; help: The Api name of the main object of the MCT Map. E.g. Production Order |
| sfy24__QrmNumberBaselineDate__c | QRM Number Baseline Date | Date | help: Baseline Date for QRM Number Index - To calculate a QRM Number, the system needs a starting point. By selecting a date here, you designate its MCT results as t… |
| sfy24__TechnicalName__c | Technical Name | Text | length 255; required; externalId; unique |

## Child relationships

- sfy24__MctCalculation__c.sfy24__MctMap__c (MD) (relationship `sfy24__MctCalculations__r`)
- sfy24__MctMapSequence__c.sfy24__MctMap__c (MD) (relationship `sfy24__MctMapSequences__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
