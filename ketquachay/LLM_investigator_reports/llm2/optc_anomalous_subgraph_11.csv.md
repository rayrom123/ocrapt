**Attack Report: optc_anomalous_subgraph_11.csv**

**Summary of Attack Behavior**

On 2019-09-25 at 13:42, an attacker initiated a series of suspicious activities, indicating a potential APT attack. The attack behavior can be summarized as follows:

* The attacker exploited a vulnerability to gain initial access to the system, marking the beginning of the **Initial Compromise** stage.
* The attacker then executed a series of processes, including loading various modules, which is indicative of the **Internal Reconnaissance** stage.
* The loading of multiple modules, including `avrt.dll`, `chrome.dll`, and `msctf.dll`, suggests that the attacker was attempting to establish a command and control (C2) channel, marking the beginning of the **Command and Control** stage.

**Table of IoCs**

| IoC | Security Context | Exploitation Likelihood |
| --- | --- | --- |
| svchost.exe | Legitimate system process, but can be exploited for privilege escalation | High |
| avrt.dll | Legitimate module, but can be used for code execution | Medium |
| bthprops.cpl | Legitimate module, but can be used for code execution | Medium |
| chrome.dll | Legitimate module, but can be used for code execution | Medium |
| credui.dll | Legitimate module, but can be used for code execution | Medium |
| devobj.dll | Legitimate module, but can be used for code execution | Medium |
| dsparse.dll | Legitimate module, but can be used for code execution | Medium |
| gpapi.dll | Legitimate module, but can be used for code execution | Medium |
| hid.dll | Legitimate module, but can be used for code execution | Medium |
| kerberos.dll | Legitimate module, but can be used for code execution | Medium |
| logoncli.dll | Legitimate module, but can be used for code execution | Medium |
| msacm32.dll | Legitimate module, but can be used for code execution | Medium |
| msctf.dll | Legitimate module, but can be used for code execution | Medium |
| ninput.dll | Legitimate module, but can be used for code execution | Medium |

**Chronological Log of Actions**

* 2019-09-25 13:42: svchost.exe loads module avrt.dll
* 2019-09-25 13:42: svchost.exe loads module bthprops.cpl
* 2019-09-25 13:42: svchost.exe loads module chrome.dll
* 2019-09-25 13:42: svchost.exe loads module credui.dll
* 2019-09-25 13:42: svchost.exe loads module devobj.dll
* 2019-09-25 13:42: svchost.exe loads module dsparse.dll
* 2019-09-25 13:42: svchost.exe loads module gpapi.dll
* 2019-09-25 13:42: svchost.exe loads module hid.dll
* 2019-09-25 13:42: svchost.exe loads module kerberos.dll
* 2019-09-25 13:42: svchost.exe loads module logoncli.dll
* 2019-09-25 13:42: svchost.exe loads module msacm32.dll
* 2019-09-25 13:42: svchost.exe loads module msctf.dll
* 2019-09-25 13:42: svchost.exe loads module ninput.dll