# Work Distribution Chart Setting (sfy24__WorkDistributionChartSetting__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Work Distribution Chart Setting Name (Text)

## Fields (6)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__ExternalId__c | Developer Name | Text | length 255; externalId; unique |
| sfy24__NotificationFilterObject__c | Notification filter object | Text | length 255; default `'sfy24__Incident__c'`; help: Enter a supported object API name (for example, sfy24__Incident__c) that should be used as the notification filter object. |
| sfy24__ParticleSizeMode__c | Particle size mode | Picklist | values: `Relative`, `Absolute`; default `Relative`; help: Select how particle size is calculated: Relative scales sizes within the current chart based on the displayed data, while Absolute uses fixed values so sizes s… |
| sfy24__ParticleSizeThreshold__c | Particle size threshold | Number | precision 10, scale 2; default `0`; help: Threshold in minutes used to scale particle size in Absolute mode. Higher values produce smaller particles for the same touch time and can reduce visual emphas… |
| sfy24__RefreshIntervalMinutes__c | Refresh Interval (minutes) | Number | precision 4, scale 0; default `2`; help: Refresh frequency in minutes. Enter 0 to disable automatic polling; otherwise use a positive whole number of minutes. |
| sfy24__UseCustomStyles__c | Use Custom Styles | Checkbox | default `false`; help: When enabled, nodes use team colors and text colors from the Team record. |

## Child relationships

- sfy24__WorkDistributionChartSettingAction__c.sfy24__WorkDistributionChartSetting__c (relationship `sfy24__WorkDistributionChartSettingActions__r`)
- sfy24__WorkDistributionNodePositions__c.sfy24__WorkDistributionChartSetting__c (relationship `sfy24__ChartNodePositions__r`)
- sfy24__WorkDistributionNotificationType__c.sfy24__WorkDistributionChartSetting__c (relationship `sfy24__NotificationTypes__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
