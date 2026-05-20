# Attack Report: Anomalous Activity Detected in optc_anomalous_subgraph_6.csv

## Summary of Attack Behavior

On September 25, 2019, at 14:21, a series of events were logged indicating the loading of multiple dynamic link libraries (DLLs) by the process `svchost.exe`. This behavior is indicative of potential malicious activity, as `svchost.exe` is a common target for attackers seeking to execute unauthorized code within a legitimate process. The loading of these modules suggests an attempt to establish a foothold within the system, which aligns with the **Initial Compromise** stage of an Advanced Persistent Threat (APT) attack.

At 14:27, the same process was observed reading the file `PERFCOUNTER.DLL`, which may indicate further reconnaissance or exploitation of system performance monitoring capabilities. This could suggest an attempt to gather information about the system or to manipulate performance metrics, potentially leading to **Internal Reconnaissance**.

## Table of Indicators of Compromise (IoCs)

| IoC                          | Security Context                                                                                     |
|------------------------------|-----------------------------------------------------------------------------------------------------|
| PERFCOUNTER.DLL             | A legitimate Windows performance monitoring library. Exploitation likelihood is moderate if misused. |
| CLBCATQ.DLL                 | A COM library used for DCOM services. Can be exploited for remote code execution.                  |
| CORPERFMONEXT.DLL           | Related to performance monitoring extensions. Low legitimate usage; moderate exploitation risk.     |
| ESSCLI.DLL                  | Part of the Windows Event Log service. Legitimate but can be exploited for privilege escalation.    |
| MSCOREEI.DLL                | .NET runtime library. Legitimate usage; high exploitation risk if used to run malicious code.      |
| MSVCR120_CLR0400.DLL        | Microsoft Visual C++ Redistributable. Legitimate but can be exploited for code injection.          |
| NCOBJAPI.DLL                | Used for network object management. Low legitimate usage; moderate exploitation risk.               |
| PDH.DLL                     | Performance Data Helper library. Legitimate usage; moderate risk if manipulated.                   |
| RASMAN.DLL                  | Remote Access Service Manager. Legitimate but can be exploited for unauthorized access.            |
| VERSION.dll                  | Provides version information for Windows components. Low risk but can be used in obfuscation.      |
| WEVTAPI.DLL                 | Windows Event Log API. Legitimate usage; moderate risk if used to manipulate logs.                 |
| WMICLNT.DLL                 | Windows Management Instrumentation client. Legitimate but can be exploited for system queries.      |
| WMIPERFCLASS.DLL            | WMI performance class. Legitimate usage; moderate risk if exploited for data gathering.            |
| WMIPROV.DLL                 | WMI provider. Legitimate but can be exploited for unauthorized access to system information.        |
| WMIPRVSE.EXE                | WMI provider host process. Legitimate usage; moderate risk if compromised.                          |
| fastprox.dll                 | Fast proxy for DCOM. Legitimate but can be exploited for remote code execution.                    |
| wbemcomn.dll                | Common WMI library. Legitimate usage; moderate risk if exploited.                                  |
| wbemprox.dll                 | WMI proxy. Legitimate but can be exploited for unauthorized access.                                 |
| wbemsvc.dll                  | WMI service. Legitimate usage; moderate risk if compromised.                                       |
| wtsapi32.dll                 | Windows Terminal Services API. Legitimate usage; moderate risk if exploited for session hijacking. |

## Chronological Log of Actions

| Time (UTC) | Action                                                                 |
|------------|------------------------------------------------------------------------|
| 14:21      | svchost.exe LOAD the module: CLBCATQ.DLL                              |
| 14:21      | svchost.exe LOAD the module: CORPERFMONEXT.DLL                        |
| 14:21      | svchost.exe LOAD the module: ESSCLI.DLL                               |
| 14:21      | svchost.exe LOAD the module: MSCOREEI.DLL                             |
| 14:21      | svchost.exe LOAD the module: MSVCR120_CLR0400.DLL                     |
| 14:21      | svchost.exe LOAD the module: NCOBJAPI.DLL                             |
| 14:21      | svchost.exe LOAD the module: PDH.DLL                                  |
| 14:21      | svchost.exe LOAD the module: PERFCOUNTER.DLL                          |
| 14:21      | svchost.exe LOAD the module: RASMAN.DLL                               |
| 14:21      | svchost.exe LOAD the module: VERSION.dll                               |
| 14:21      | svchost.exe LOAD the module: WEVTAPI.DLL                              |
| 14:21      | svchost.exe LOAD the module: WMICLNT.DLL                              |
| 14:21      | svchost.exe LOAD the module: WMIPERFCLASS.DLL                         |
| 14:21      | svchost.exe LOAD the module: WMIPROV.DLL                              |
| 14:21      | svchost.exe LOAD the module: WMIPRVSE.EXE                             |
| 14:21      | svchost.exe LOAD the module: fastprox.dll                              |
| 14:21      | svchost.exe LOAD the module: wbemcomn.dll                             |
| 14:21      | svchost.exe LOAD the module: wbemprox.dll                             |
| 14:21      | svchost.exe LOAD the module: wbemsvc.dll                              |
| 14:21      | svchost.exe LOAD the module: wtsapi32.dll                             |
| 14:27      | svchost.exe READ the file: PERFCOUNTER.DLL                           |

This report highlights the potential malicious activity associated with the `svchost.exe` process and the modules loaded during the incident, indicating a need for further investigation and monitoring of the affected system.