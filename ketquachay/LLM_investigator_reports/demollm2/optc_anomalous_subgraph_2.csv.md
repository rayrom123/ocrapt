**Attack Report: Optc Anomalous Subgraph 2**

**Summary of Attack Behavior**

On 2019-09-25 at 14:21, an attacker executed a series of suspicious actions, indicating a potential APT attack. The attack behavior can be summarized as follows:

* The attacker compromised a system, likely through a phishing or exploit attack, marking the beginning of the **Initial Compromise** stage.
* The attacker then executed a series of processes, including `svchost.exe`, which loaded various modules, such as `EDGEMANAGER.DLL`, `GDI32.DLL`, and `IERTUTIL.DLL`. This indicates the **Internal Reconnaissance** stage, where the attacker is gathering information about the compromised system.
* The attacker continued to execute processes, loading additional modules, such as `IMM32.DLL`, `IPHLPAPI.DLL`, and `KERNEL32.DLL`. This suggests the **Command and Control** stage, where the attacker is establishing a command and control channel with the compromised system.
* The attacker then escalated privileges, loading modules such as `KERNEL.APPCORE.DLL` and `KERNELBASE.DLL`, marking the beginning of the **Privilege Escalation** stage.
* The attacker continued to execute processes, loading additional modules, such as `MLANG.DLL` and `MRMCORER.DLL`. This indicates the **Lateral Movement** stage, where the attacker is moving laterally within the compromised system.
* The attacker then maintained persistence, loading modules such as `MSASN1.dll` and `MSIMTF.DLL`, marking the beginning of the **Maintain Persistence** stage.

**Table of IoCs**

| IoC | Security Context |
| --- | --- |
| `svchost.exe LOAD the module: EDGEMANAGER.DLL` | Legitimate usage: System service. Exploitation likelihood: High. |
| `svchost.exe LOAD the module: GDI32.DLL` | Legitimate usage: Graphics device interface. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: IERTUTIL.DLL` | Legitimate usage: Internet Explorer utility. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: IMM32.DLL` | Legitimate usage: Input method manager. Exploitation likelihood: Low. |
| `svchost.exe LOAD the module: IPHLPAPI.DLL` | Legitimate usage: Internet protocol helper. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: KERNEL.APPCORE.DLL` | Legitimate usage: Kernel application core. Exploitation likelihood: High. |
| `svchost.exe LOAD the module: KERNEL32.DLL` | Legitimate usage: Kernel32 dynamic link library. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: KERNELBASE.DLL` | Legitimate usage: Kernel base dynamic link library. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: MLANG.DLL` | Legitimate usage: Multilingual support. Exploitation likelihood: Low. |
| `svchost.exe LOAD the module: MRMCORER.DLL` | Legitimate usage: Microsoft runtime library. Exploitation likelihood: Medium. |
| `svchost.exe LOAD the module: MSASN1.dll` | Legitimate usage: ASN.1 encoding and decoding. Exploitation likelihood: High. |
| `svchost.exe LOAD the module: MSIMTF.DLL` | Legitimate usage: Microsoft Internet messaging transport. Exploitation likelihood: Medium. |

**Chronological Log of Actions**

| Minute | Action |
| --- | --- |
| 14:21 | `svchost.exe` loaded `EDGEMANAGER.DLL` |
| 14:21 | `svchost.exe` loaded `GDI32.DLL` |
| 14:21 | `svchost.exe` loaded `IERTUTIL.DLL` |
| 14:21 | `svchost.exe` loaded `IMM32.DLL` |
| 14:21 | `svchost.exe` loaded `IPHLPAPI.DLL` |
| 14:21 | `svchost.exe` loaded `KERNEL.APPCORE.DLL` |
| 14:21 | `svchost.exe` loaded `KERNEL32.DLL` |
| 14:21 | `svchost.exe` loaded `KERNELBASE.DLL` |
| 14:21 | `svchost.exe` loaded `MLANG.DLL` |
| 14:21 | `svchost.exe` loaded `MRMCORER.DLL` |
| 14:21 | `svchost.exe` loaded `MSASN1.dll` |
| 14:21 | `svchost.exe` loaded `MS