# Attack Report: Anomalous Activity Detected in optc_anomalous_subgraph_0.csv

## Summary of Attack Behavior

On September 25, 2019, a series of anomalous activities were recorded involving the process `svchost.exe`. The actions taken during this incident suggest potential malicious behavior, indicative of an Advanced Persistent Threat (APT) attack. The key events include multiple file modifications, deletions, and the creation of temporary files, which are characteristic of the **Covering Tracks** stage of an APT attack. 

The timeline of events shows that `svchost.exe` was actively manipulating files related to application deployment and history, which could indicate an attempt to hide traces of malicious activity or to manipulate system settings. The repeated modifications and deletions of files suggest an effort to maintain persistence and control over the system.

## Table of IoCs Detected

| IoC                                                                 | Security Context                                                                                     |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_2.rslc | Potentially a malicious file related to user-specific settings; exploitation likelihood is moderate. |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_18.rslc | Similar to above, may indicate unauthorized changes to user settings; moderate exploitation risk.   |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_17.rslc | Indicates potential manipulation of user data; moderate risk of exploitation.                       |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_16.rslc | May be linked to unauthorized access; moderate exploitation likelihood.                             |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_15.rslc | Potentially a malicious file; moderate risk of exploitation.                                        |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_13.rslc | Indicates possible unauthorized changes; moderate exploitation risk.                                |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_12.rslc | May indicate manipulation of system files; moderate risk of exploitation.                           |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_11.rslc | Potentially linked to unauthorized access; moderate exploitation likelihood.                        |
| 5ca5016d-f3cc-43a6-8794-aa362af158cf_S-1-5-21-4190936083-3304963419-1584388968-1105_10.rslc | Indicates possible malicious activity; moderate risk of exploitation.                               |
| 1527c705-839a-4832-9118-54d4Bd6a0c89_10.0.15063.1716_neutral_neutral_cw5n1h2txyewy | Could be a legitimate file; low exploitation risk unless associated with other IoCs.               |
| 1334242792.pri                                                      | May indicate a legitimate process; low exploitation risk.                                          |
| 1698925018.pri                                                      | Likely a benign file; low risk of exploitation.                                                    |
| Holoshell_10.0.15063.1746_neutral__cw5n1h2txyewy.xml              | Could be a legitimate application file; low exploitation risk.                                     |
| c5e2524a-ea46-4f67-841f-6a9465d9d515_cw5n1h2txyewy                | Potentially benign; low risk of exploitation.                                                      |

## Chronological Log of Actions

### September 25, 2019

- **13:44** 
  - `svchost.exe` READ the file: `AppxSignature.p7x`
  - `svchost.exe` READ the file: `APPXDEPLOYMENTEXTENSIONS.DESKTOP.DLL`
  - `svchost.exe` MODIFY the file: `INetHistory`
  - `svchost.exe` MODIFY the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_14.rslc`
  - `svchost.exe` MODIFY a file.
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_14.rslc`
  - `svchost.exe` CREATE the file: `TempState`

- **13:49**
  - `svchost.exe` MODIFY the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_15.rslc`
  - `svchost.exe` MODIFY the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_13.rslc`
  - `svchost.exe` MODIFY a file.
  - `svchost.exe` DELETE the file: `S-1-5-21-4190936083-3304963419-1584388968-1105`
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_7.rslc`
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_6.rslc`
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_4.rslc`
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_3.rslc`
  - `svchost.exe` DELETE the file: `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_2.rslc`

This report highlights the suspicious activities associated with `svchost.exe`, indicating a potential APT attack that requires further investigation and remediation.