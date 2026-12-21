# MCT Calculation (sfy24__MctCalculation__c)

- App: factory
- Kind: Custom Object
- Sharing model: ControlledByParent (external: ControlledByParent)
- Description: Set an interval on the MCT Map (FTMS) which stores the MCT metrics (touch - and waiting time, and QRM Number) in this object on the calculation date.
- Name field: MCT Calculation Name (Text)

## Fields (18)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__CalculationDate__c | Calculation Date | DateTime | help: Date on which the MCT calculation for the MCT Map(FTMS) has run. |
| sfy24__ExternalId__c | External Id | Text | length 255; externalId; unique |
| sfy24__MapDirectWaitingTime__c | Total Map Direct Waiting Time (sec.) | Number | precision 18, scale 2; help: The MCT Map total of waiting time in seconds of all the records that were directly indicated as waiting time. Note that the median is taken if the step is the… |
| sfy24__MapTouchTime__c | Total Map Touch Time (sec.) | Number | precision 18, scale 2; help: The total touch time in seconds of all the steps in the entire MCT Map. Note that the median is taken if the step is the same in the data set. |
| sfy24__MapWaitingTime__c | Total Map Waiting Time (sec.) | Number | precision 18, scale 2; help: The total waiting time in seconds of all the steps in the entire MCT Map. Note that the median is taken if the step is the same in the data set. |
| sfy24__MapWaitingTimeBetweenSteps__c | Total Map Waiting Time Between Steps | Number | precision 18, scale 2; help: The MCT Map total of automatically determined waiting time in seconds between the different steps. Note that the median is taken if the operation subject is th… |
| sfy24__MapWaitingTimeInStep__c | Total Waiting Time In Step | Number | precision 18, scale 2; help: The MCT Map total of automatically determined waiting time in seconds between the same steps. E.g. a time entry for the same operation that has been started/st… |
| sfy24__MctMap__c | MCT Map (FTMS) | MasterDetail | MD → sfy24__MctMap__c (relationship sfy24__MctMap__r; child relationship sfy24__MctCalculations__r) |
| sfy24__MctThroughputTime__c | MCT Throughput Time (sec.) | Number | precision 18, scale 2; help: The throughput time in seconds across the Manufacturing Critical Path (waiting time + touch time). Note that the median is taken if the operation subject is th… |
| sfy24__MctThroughputTimeDays__c | MCT Throughput Time (days) | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__MctTouchTime__c | MCT Touch Time (sec.) | Number | precision 18, scale 2; help: The touch time in seconds across the Manufacturing Critical Path.Note that the median is taken if the operation subject is the same in the data set. |
| sfy24__MctTouchTimeDays__c | MCT Touch Time (days) | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__MctTouchTimePerc__c | MCT Touch Time (%) | Formula | formula (returns Percent); precision 18, scale 2 |
| sfy24__MctWaitingTime__c | MCT Waiting Time (sec.) | Number | precision 18, scale 2; help: The waiting time in seconds across the Manufacturing Critical Path (non value adding activities). Note that the median is taken if the operation subject is the… |
| sfy24__MctWaitingTimeDays__c | MCT Waiting Time (days) | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__MctWaitingTimePerc__c | MCT Waiting Time (%) | Formula | formula (returns Percent); precision 18, scale 2 |
| sfy24__QrmNumber__c | QRM Number | Formula | formula (returns Number); precision 18, scale 2 |
| sfy24__QrmNumberBaseline__c | QRM Number Baseline | Lookup | Lookup → sfy24__MctCalculation__c (relationship sfy24__QrmNumberBaseline__r; child relationship sfy24__QrmNumberBaseLines__r); help: To calculate the QRM Number you need a Base Period MCT. |

## Child relationships

- sfy24__MctCalculation__c.sfy24__QrmNumberBaseline__c (relationship `sfy24__QrmNumberBaseLines__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
