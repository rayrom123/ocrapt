**Attack Report: Optc Anomalous Subgraph 16**

**Summary of Attack Behavior**

On September 25, 2019, at 14:36, an attacker initiated a series of processes, indicating the **Initial Compromise** stage of the APT attack. The attacker executed the `python.exe` process 12 times, with the flow `142.20.56.52`, and another 12 times with the flow `142.20.61.132`. This was followed by the execution of the `python.exe` process 3 times with the flow `142.20.61.131`. The attacker continued to execute the `python.exe` process with the flow `142.20.56.52` at 14:37, and with the flow `142.20.61.132` at 14:37. The attacker then executed the `python.exe` process with the flow `142.20.61.131` at 14:37. The attacker's actions at 14:38 indicate the **Maintain Persistence** stage, as they continued to execute the `python.exe` process with the flow `142.20.56.52` and `142.20.61.132`.

**Table of IoCs**

| IoC | Security Context |
| --- | --- |
| 142.20.56.52 | External IP address, likely used for initial compromise. Exploitation likelihood: High. |
| 142.20.61.132 | External IP address, likely used for command and control. Exploitation likelihood: High. |
| 142.20.61.131 | External IP address, likely used for command and control. Exploitation likelihood: High. |
| python.exe | Executable file, potentially used for malicious activities. Exploitation likelihood: Moderate. |

**Chronological Log of Actions**

* 14:36: The attacker executed the `python.exe` process 12 times with the flow `142.20.56.52`.
* 14:36: The attacker executed the `python.exe` process 12 times with the flow `142.20.61.132`.
* 14:36: The attacker executed the `python.exe` process 3 times with the flow `142.20.61.131`.
* 14:37: The attacker executed the `python.exe` process with the flow `142.20.56.52`.
* 14:37: The attacker executed the `python.exe` process with the flow `142.20.61.132`.
* 14:37: The attacker executed the `python.exe` process with the flow `142.20.61.131`.
* 14:38: The attacker executed the `python.exe` process with the flow `142.20.56.52`.
* 14:38: The attacker executed the `python.exe` process with the flow `142.20.61.132`.