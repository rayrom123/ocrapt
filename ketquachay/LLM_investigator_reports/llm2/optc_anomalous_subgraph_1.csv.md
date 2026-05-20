**Attack Report: Optc Anomalous Subgraph 1**

**Summary of Attack Behavior**

On 2019-09-25 at 10:28, an attacker initiated a series of suspicious events, indicating a potential APT attack. The attack appears to be in the **Initial Compromise** stage, where the attacker is attempting to establish a foothold on the system.

The attacker's actions include loading multiple modules into the svchost.exe process, which is a legitimate Windows system process. However, the loading of these modules may be an attempt to inject malicious code or escalate privileges.

**Table of IoCs and Security Context**

| IoC | Security Context |
| --- | --- |
| svchost.exe | Legitimate Windows system process, but may be exploited for privilege escalation. |
| imm32.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| kernel32.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| msvcrt.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| mswsock.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| netutils.dll | A legitimate Windows library, but may be exploited for lateral movement. (Likelihood: Low) |
| nsi.dll | A legitimate Windows library, but may be exploited for privilege escalation. (Likelihood: Moderate) |
| ntdll.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| rsaenh.dll | A Windows API library, but may be exploited for code injection. (Likelihood: Moderate) |
| sechost.dll | A legitimate Windows library, but may be exploited for privilege escalation. (Likelihood: Moderate) |
| srvcli.dll | A legitimate Windows library, but may be exploited for lateral movement. (Likelihood: Low) |
| sspicli.dll | A legitimate Windows library, but may be exploited for privilege escalation. (Likelihood: Moderate) |
| winhttp.dll | A legitimate Windows library, but may be exploited for lateral movement. (Likelihood: Low) |
| wininet.dll | A legitimate Windows library, but may be exploited for lateral movement. (Likelihood: Low) |

**Chronological Log of Actions**

* 10:28: The attacker initiates the loading of multiple modules into the svchost.exe process.
* 10:28: The attacker loads imm32.dll into the svchost.exe process.
* 10:28: The attacker loads kernel32.dll into the svchost.exe process.
* 10:28: The attacker loads msvcrt.dll into the svchost.exe process.
* 10:28: The attacker loads mswsock.dll into the svchost.exe process.
* 10:28: The attacker loads netutils.dll into the svchost.exe process.
* 10:28: The attacker loads nsi.dll into the svchost.exe process.
* 10:28: The attacker loads ntdll.dll into the svchost.exe process.
* 10:28: The attacker loads rsaenh.dll into the svchost.exe process.
* 10:28: The attacker loads sechost.dll into the svchost.exe process.
* 10:28: The attacker loads srvcli.dll into the svchost.exe process.
* 10:28: The attacker loads sspicli.dll into the svchost.exe process.
* 10:28: The attacker loads winhttp.dll into the svchost.exe process.
* 10:28: The attacker loads wininet.dll into the svchost.exe process.

Note: The likelihood of exploitation is based on the attacker's actions and the potential for code injection or privilege escalation. The likelihood is categorized as Low, Moderate, or High based on the potential impact of the IoC.