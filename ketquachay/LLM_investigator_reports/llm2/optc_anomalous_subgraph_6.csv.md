**Attack Report: optc_anomalous_subgraph_6.csv**

**Summary of Attack Behavior**

On 2019-09-25, an attacker executed a series of suspicious actions, indicating a potential APT attack. The attack began with the loading of several modules by the process `svchost.exe` at 14:21. These modules included `WMIPERFCLASS.DLL`, `WMIPROV.DLL`, `WMIPRVSE.EXE`, `fastprox.dll`, `wbemcomn.dll`, `wbemprox.dll`, `wbemsvc.dll`, and `wtsapi32.dll`. This activity suggests **Initial Compromise** and **Internal Reconnaissance** stages of the APT attack.

At 14:27, the process `svchost.exe` read the file `PERFCOUNTER.DLL`. This action may indicate **Lateral Movement** and **Maintain Persistence** stages of the APT attack.

**Table of IoCs**

| IoC | Security Context |
| --- | --- |
| svchost.exe | Legitimate Windows process, but exploited for privilege escalation (High) |
| WMIPERFCLASS.DLL | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| WMIPROV.DLL | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| WMIPRVSE.EXE | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| fastprox.dll | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| wbemcomn.dll | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| wbemprox.dll | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| wbemsvc.dll | Windows Management Instrumentation (WMI) module, exploited for privilege escalation (High) |
| wtsapi32.dll | Windows API, exploited for privilege escalation (High) |
| PERFCOUNTER.DLL | Windows API, exploited for privilege escalation (High) |

**Chronological Log of Actions**

| Minute | Action |
| --- | --- |
| 14:21 | `svchost.exe` loads `WMIPERFCLASS.DLL` |
| 14:21 | `svchost.exe` loads `WMIPROV.DLL` |
| 14:21 | `svchost.exe` loads `WMIPRVSE.EXE` |
| 14:21 | `svchost.exe` loads `fastprox.dll` |
| 14:21 | `svchost.exe` loads `wbemcomn.dll` |
| 14:21 | `svchost.exe` loads `wbemprox.dll` |
| 14:21 | `svchost.exe` loads `wbemsvc.dll` |
| 14:21 | `svchost.exe` loads `wtsapi32.dll` |
| 14:27 | `svchost.exe` reads `PERFCOUNTER.DLL` |