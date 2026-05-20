**Attack Report: Optc Anomalous Subgraph 11**

**Summary of Attack Behavior**

The attack behavior observed in the optc_anomalous_subgraph_11.csv document suggests a series of suspicious process loads by the svchost.exe process. This behavior is indicative of an **Initial Compromise** stage of an Advanced Persistent Threat (APT) attack.

On 2019-09-25 at 13:42, the svchost.exe process loaded multiple modules, including:

* avrt.dll
* bthprops.cpl
* chrome.dll
* credui.dll
* devobj.dll
* dsparse.dll
* gpapi.dll
* hid.dll
* kerberos.dll
* logoncli.dll
* msacm32.dll
* msctf.dll
* ninput.dll

These module loads are likely part of a malicious payload, which is attempting to establish a foothold on the compromised system.

**Table of IoCs**

| IoC | Security Context |
| --- | --- |
| svchost.exe | Legitimate Windows system process, but can be exploited for privilege escalation. Likelihood: High |
| avrt.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| bthprops.cpl | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| chrome.dll | Legitimate Google Chrome module, but can be used for malicious purposes. Likelihood: Medium |
| credui.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| devobj.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| dsparse.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| gpapi.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| hid.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| kerberos.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| logoncli.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| msacm32.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| msctf.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |
| ninput.dll | Legitimate Windows module, but can be used for malicious purposes. Likelihood: Medium |

**Chronological Log of Actions**

* 2019-09-25 13:42: svchost.exe loads avrt.dll
* 2019-09-25 13:42: svchost.exe loads bthprops.cpl
* 2019-09-25 13:42: svchost.exe loads chrome.dll
* 2019-09-25 13:42: svchost.exe loads credui.dll
* 2019-09-25 13:42: svchost.exe loads devobj.dll
* 2019-09-25 13:42: svchost.exe loads dsparse.dll
* 2019-09-25 13:42: svchost.exe loads gpapi.dll
* 2019-09-25 13:42: svchost.exe loads hid.dll
* 2019-09-25 13:42: svchost.exe loads kerberos.dll
* 2019-09-25 13:42: svchost.exe loads logoncli.dll
* 2019-09-25 13:42: svchost.exe loads msacm32.dll
* 2019-09-25 13:42: svchost.exe loads msctf.dll
* 2019-09-25 13:42: svchost.exe loads ninput.dll

Note: The chronological log of actions is limited to the information provided in the optc_anomalous_subgraph_11.csv document.