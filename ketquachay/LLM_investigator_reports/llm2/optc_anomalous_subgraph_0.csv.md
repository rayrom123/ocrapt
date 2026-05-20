**Attack Report: Optc Anomalous Subgraph 0**
=============================================

**Summary of Attack Behavior**
-----------------------------

The attack behavior observed in the optc_anomalous_subgraph_0.csv document suggests a targeted attack on a Windows system. The attack started with the process `svchost.exe` reading the file `WindowsApps` on 2019-09-25 13:44. This event marks the **Initial Compromise** stage of the APT attack.

Subsequently, the process `svchost.exe` read the file `resources.pri` on the same timestamp, indicating an attempt to gather information about the system. This event is associated with the **Internal Reconnaissance** stage.

The process `svchost.exe` then wrote to several files, including `$Logfile`, `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_13.rslc`, `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_14.rslc`, and `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_15.rslc`. These events are indicative of the **Command and Control** stage, where the attacker is establishing a connection with the compromised system.

The attack appears to be focused on maintaining persistence on the system, as evidenced by the repeated writing to the same files. This behavior is consistent with the **Maintain Persistence** stage of the APT attack.

**Table of IoCs**
-----------------

| IoC | Security Context |
| --- | --- |
| 0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_3.rslc | Malicious file, high likelihood of exploitation |
| 0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_4.rslc | Malicious file, high likelihood of exploitation |
| 0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_6.rslc | Malicious file, high likelihood of exploitation |
| 0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_7.rslc | Malicious file, high likelihood of exploitation |

**Chronological Log of Actions**
-------------------------------

| Minute | Action |
| --- | --- |
| 13:44 | `svchost.exe` reads `WindowsApps` |
| 13:44 | `svchost.exe` reads `resources.pri` |
| 13:44 | `svchost.exe` writes to `$Logfile` |
| 13:44 | `svchost.exe` writes to `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_13.rslc` |
| 13:44 | `svchost.exe` writes to `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_14.rslc` |
| 13:44 | `svchost.exe` writes to `0239d121-8ed3-4b1e-95eb-5b7f9a6314ea_S-1-5-21-4190936083-3304963419-1584388968-1105_15.rslc` |