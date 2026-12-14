# MCT Map Sequence (sfy24__MctMapSequence__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: A sequence is a set of Steps that are performed in a specific order. It can be executed in parallel with another sequence.
- Name field: Sequence Name (Text)

## Fields (12)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__FilterInfo__c | Filter Sequence | LongTextArea | length 32768; help: Define which records are in this sequence. |
| sfy24__MctMap__c | MCT Map (FTMS) | MasterDetail | MD → sfy24__MctMap__c (relationship sfy24__MctMap__r; child relationship sfy24__MctMapSequences__r) |
| sfy24__SequenceNameFieldType__c | Type | Picklist | restricted; values: `reference`, `value`; default `reference`; help: Reference : choose a field from which the value of the sequence name must be taken. (e.g. Subject from operation) Value : hard code a name that this particular… |
| sfy24__SequenceNumber__c | Sequence Number | Number | precision 10, scale 0; help: Manual entered identifier of the sequence in which the step resides. |
| sfy24__SequenceNumberField__c | Reference | Text | length 255; help: Contains the api name of the field in the chosen sequence object from which the numbering must be taken. |
| sfy24__SequenceNumberFieldType__c | Type | Picklist | restricted; values: `reference`, `value`; default `reference`; help: Reference : choose a field from which the value of the sequence number must be taken. (e.g. Sequence from operation) Value : hard code a number that this parti… |
| sfy24__SequenceParallelNumber__c | Sequence Parallel Number | Number | precision 10, scale 0; help: If different sequences have the same parallel number they are executed in parallel. Use this field to define a parallel number manually. Used in conjunction wi… |
| sfy24__SequenceParallelNumberField__c | Reference | Text | length 255; help: Contains the api name of the field in the chosen sequence object from which the parallel sequence number must be taken. If sequences have the same parallel num… |
| sfy24__SequenceParallelNumberFieldType__c | Type | Picklist | restricted; values: `reference`, `value`; help: Reference : choose a field from which the value of the parallel sequence number must be taken. If sequences have the same parallel number then it means that th… |
| sfy24__SequenceRelationshipName__c | Sequence Relationship | Text | length 255; help: The relationship field (__r) between the main object and the sequence. E.g. Operation |
| sfy24__SequenceRelationshipObjectName__c | Sequence Relationship Object Name | Text | length 255; help: The type of relationship field between the main object and the sequence. E.g. Operation__c |

## Child relationships

- sfy24__MctMapStep__c.sfy24__Sequence__c (MD) (relationship `sfy24__MctMapSteps__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
