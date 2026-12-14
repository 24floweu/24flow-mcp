# Address (sap) (sfy24__SapB1Address__c)

- App: factory
- Kind: Custom Object
- Sharing model: ReadWrite (external: Private)
- Name field: Address Name (Text)

## Fields (11)

| API name | Label | Type | Details |
|---|---|---|---|
| sfy24__Account__c | Account | Lookup | Lookup → Account (relationship sfy24__Account__r; child relationship sfy24__Addresses__r) |
| sfy24__Address__c | Address | Formula | formula (returns Text) |
| sfy24__Address_Type__c | Address Type | Picklist | restricted; values: `bo_BillTo`, `bo_ShipTo` |
| sfy24__Block__c | Block | Text | length 255 |
| sfy24__City__c | City | Text | length 255; required |
| sfy24__Country__c | Country | Picklist | global value set `Countries`; restricted; values: `BE` (Belgium), `LU` (Luxembourg), `DE` (Germany), `ES` (Spain), `AD` (Andorra), `AE` (United Arab Emirates), `AF` (Afghanistan), `AG` (Antigua and Barbuda), `AI` (Anguilla), `AL` (Albania), `AM` (Armenia), `AO` (Angola), `AQ` (Antarctica), `AR` (Argentina), `AT` (Austria), `AU` (Australia), `AW` (Aruba), `AX` (Aland Islands), `AZ` (Azerbaijan), `BA` (Bosnia and Herzegovina), `BB` (Barbados), `BD` (Bangladesh), `BF` (Burkina Faso), `BG` (Bulgaria), `BH` (Bahrain), `BI` (Burundi), `BJ` (Benin), `BL` (Saint Barthélemy), `BM` (Bermuda), `BN` (Brunei Darussalam), `BO` (Bolivia, Plurinational State of), `BQ` (Bonaire, Sint Eustatius and Saba), `BR` (Brazil), `BS` (Bahamas), `BT` (Bhutan), `BV` (Bouvet Island), `BW` (Botswana), `BY` (Belarus), `BZ` (Belize), `CA` (Canada), `CC` (Cocos (Keeling) Islands), `CD` (Congo, the Democratic Republic of the), `CF` (Central African Republic), `CG` (Congo), `CH` (Switzerland), `CI` (Cote d'Ivoire), `CK` (Cook Islands), `CL` (Chile), `CM` (Cameroon), `CN` (P.R. China), `CO` (Colombia), `CR` (Costa Rica), `CU` (Cuba), `CV` (Cape Verde), `CW` (Curaçao), `CX` (Christmas Island), `CY` (Cyprus), `CZ` (Czech Republic), `DJ` (Djibouti), `DK` (Denmark), `DM` (Dominica), `DO` (Dominican Republic), `DZ` (Algeria), `EC` (Ecuador), `EE` (Estonia), `EG` (Egypt), `EH` (Western Sahara), `ER` (Eritrea), `ET` (Ethiopia), `FI` (Finland), `FJ` (Fiji), `FK` (Falkland Islands (Malvinas)), `FO` (Faroe Islands), `FR` (France), `GA` (Gabon), `GB` (United Kingdom), `GD` (Grenada), `GE` (Georgia), `GF` (French Guiana), `GG` (Guernsey), `GH` (Ghana), `GI` (Gibraltar), `GL` (Greenland), `GM` (Gambia), `GN` (Guinea), `GP` (Guadeloupe), `GQ` (Equatorial Guinea), `GR` (Greece), `GS` (South Georgia and the South Sandwich Islands), `GT` (Guatemala), `GW` (Guinea-Bissau), `GY` (Guyana), `HK` (Hong Kong), `HM` (Heard Island and McDonald Islands), `HN` (Honduras), `HR` (Croatia), `HT` (Haiti), `HU` (Hungary), `ID` (Indonesia), `IE` (Ireland), `IL` (Israel), `IM` (Isle of Man), `IN` (India), `IO` (British Indian Ocean Territory), `IQ` (Iraq), `IR` (Iran, Islamic Republic of), `IS` (Iceland), `IT` (Italy), `JE` (Jersey), `JM` (Jamaica), `JO` (Jordan), `JP` (Japan), `KE` (Kenya), `KG` (Kyrgyzstan), `KH` (Cambodia), `KI` (Kiribati), `KM` (Comoros), `KN` (Saint Kitts and Nevis), `KP` (Korea, Democratic People's Republic of), `KR` (Korea, Republic of), `KW` (Kuwait), `KY` (Cayman Islands), `KZ` (Kazakhstan), `LA` (Lao People's Democratic Republic), `LB` (Lebanon), `LC` (Saint Lucia), `LI` (Liechtenstein), `LK` (Sri Lanka), `LR` (Liberia), `LS` (Lesotho), `LT` (Lithuania), `LV` (Latvia), `LY` (Libya), `MA` (Morocco), `MC` (Monaco), `MD` (Moldova, Republic of), `ME` (Montenegro), `MF` (Saint Martin (French part)), `MG` (Madagascar), `MK` (Macedonia, the former Yugoslav Republic of), `ML` (Mali), `MM` (Myanmar), `MN` (Mongolia), `MO` (Macao), `MQ` (Martinique), `MR` (Mauritania), `MS` (Montserrat), `MT` (Malta), `MU` (Mauritius), `MV` (Maldives), `MW` (Malawi), `MX` (Mexico), `MY` (Malaysia), `MZ` (Mozambique), `NA` (Namibia), `NC` (New Caledonia), `NE` (Niger), `NF` (Norfolk Island), `NG` (Nigeria), `NI` (Nicaragua), `NL` (Netherlands), `NO` (Norway), `NP` (Nepal), `NR` (Nauru), `NU` (Niue), `NZ` (New Zealand), `OM` (Oman), `PA` (Panama), `PE` (Peru), `PF` (French Polynesia), `PG` (Papua New Guinea), `PH` (Philippines), `PK` (Pakistan), `PL` (Poland), `PM` (Saint Pierre and Miquelon), `PN` (Pitcairn), `PS` (Palestine), `PT` (Portugal), `PY` (Paraguay), `QA` (Qatar), `RE` (Reunion), `RO` (Romania), `RS` (Serbia), `RU` (Russian Federation), `RW` (Rwanda), `SA` (Saudi Arabia), `SB` (Solomon Islands), `SC` (Seychelles), `SD` (Sudan), `SE` (Sweden), `SG` (Singapore), `SH` (Saint Helena, Ascension and Tristan da Cunha), `SI` (Slovenia), `SJ` (Svalbard and Jan Mayen), `SK` (Slovakia), `SL` (Sierra Leone), `SM` (San Marino), `SN` (Senegal), `SO` (Somalia), `SR` (Suriname), `SS` (South Sudan), `ST` (Sao Tome and Principe), `SV` (El Salvador), `SX` (Sint Maarten (Dutch part)), `SY` (Syrian Arab Republic), `SZ` (Swaziland), `TC` (Turks and Caicos Islands), `TD` (Chad), `TF` (French Southern Territories), `TG` (Togo), `TH` (Thailand), `TJ` (Tajikistan), `TK` (Tokelau), `TL` (Timor-Leste), `TM` (Turkmenistan), `TN` (Tunisia), `TO` (Tonga), `TR` (Turkey), `TT` (Trinidad and Tobago), `TV` (Tuvalu), `TW` (Taiwan), `TZ` (Tanzania, United Republic of), `UA` (Ukraine), `UG` (Uganda), `UK` (United Kingdom UK), `US` (United States), `UY` (Uruguay), `UZ` (Uzbekistan), `VA` (Holy See (Vatican City State)), `VC` (Saint Vincent and the Grenadines), `VE` (Venezuela, Bolivarian Republic of), `VG` (Virgin Islands, British), `VN` (Vietnam), `VU` (Vanuatu), `WF` (Wallis and Futuna), `WS` (Samoa), `YE` (Yemen), `YT` (Mayotte), `ZA` (South Africa), `ZM` (Zambia), `ZW` (Zimbabwe); required |
| sfy24__External_Account_Id__c | External Account Id | Text | length 128 |
| sfy24__External_Id__c | External Id | Text | length 255; required; externalId; unique |
| sfy24__Geolocation__c | Geolocation | Location |  |
| sfy24__Postal_Code__c | Postal Code | Text | length 20 |
| sfy24__Street__c | Street | Text | length 255; required |

## Child relationships

- sfy24__ProductionOrder__c.sfy24__Address__c (relationship `sfy24__ProductionOrders__r`)

## Validation rules

(none)

## Record types

(none)

## Field sets

(none)
