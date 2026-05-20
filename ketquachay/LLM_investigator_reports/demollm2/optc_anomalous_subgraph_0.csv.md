**Attack Report**

**Summary of Attack Behavior**

The attack behavior observed in the optc_anomalous_subgraph_0.csv document suggests a malicious activity carried out by the process 'svchost.exe' on 2019-09-25 14:00. The attacker created, modified, and wrote to several files, indicating a potential attempt to maintain persistence and exfiltrate data.

The key events and actions taken during the incident include:

*   The process 'svchost.exe' created the file 'settings.dat' 13 times, indicating an attempt to maintain persistence.
*   The process 'svchost.exe' modified the file 'settings.dat' 13 times, suggesting an attempt to modify system settings.
*   The process 'svchost.exe' wrote to the file 'S-1-5-21-4190936083-3304963419-1584388968-1105.pckgdep' 13 times, indicating an attempt to exfiltrate data.
*   The process 'svchost.exe' created the file 'INetCache' 12 times, suggesting an attempt to cache internet data.
*   The process 'svchost.exe' created the file 'Temp' 12 times, indicating an attempt to create temporary files.
*   The process 'svchost.exe' modified the file 'INetCache' 12 times, suggesting an attempt to modify cached internet data.
*   The process 'svchost.exe' modified the file 'Temp' 12 times, indicating an attempt to modify temporary files.
*   The process 'svchost.exe' created the file 'AC' 11 times, suggesting an attempt to create system files.
*   The process 'svchost.exe' created the file 'LocalCache' 10 times, indicating an attempt to create local cache files.
*   The process 'svchost.exe' wrote to the file 'settings.dat' 10 times, suggesting an attempt to exfiltrate data.
*   The process 'svchost.exe' read the file 'AppxManifest.xml' 9 times, indicating an attempt to read system files.

Based on the observed behavior, the attack can be categorized as follows:

*   **Initial Compromise**: The attack begins with the process 'svchost.exe' creating and modifying system files, indicating an attempt to gain initial access to the system.
*   **Internal Reconnaissance**: The process 'svchost.exe' reads the file 'AppxManifest.xml' 9 times, suggesting an attempt to gather information about the system.
*   **Command and Control**: The process 'svchost.exe' writes to several files, indicating an attempt to establish command and control over the system.
*   **Privilege Escalation**: The process 'svchost.exe' creates and modifies system files, suggesting an attempt to escalate privileges.
*   **Lateral Movement**: The process 'svchost.exe' creates and modifies files in different directories, indicating an attempt to move laterally within the system.
*   **Maintain Persistence**: The process 'svchost.exe' creates and modifies system files, suggesting an attempt to maintain persistence.
*   **Data Exfiltration**: The process 'svchost.exe' writes to several files, indicating an attempt to exfiltrate data.
*   **Covering Tracks**: The process 'svchost.exe' modifies and creates system files, suggesting an attempt to cover its tracks.

**Table of IoCs**

| IoC | Legitimate Usage | Exploitation Likelihood |
| --- | --- | --- |
| 2 | Unknown | High |

**Chronological Log of Actions**

| Minute | Action |
| --- | --- |
| 14:00 | Process 'svchost.exe' created the file 'settings.dat' 13 times. |
| 14:00 | Process 'svchost.exe' modified the file 'settings.dat' 13 times. |
| 14:00 | Process 'svchost.exe' wrote to the file 'S-1-5-21-4190936083-3304963419-1584388968-1105.pckgdep' 13 times. |
| 14:00 | Process 'svchost.exe' created the file 'INetCache' 12 times. |
| 14:00 | Process 'svchost.exe' created the file 'Temp' 12 times. |
| 14:00 | Process 'svchost.exe' modified the file 'INetCache' 12 times. |
| 14:00 | Process 'svchost.exe' modified the file 'Temp' 12 times. |
| 14:00 | Process 'svchost.exe' created the file 'AC' 11 times. |
| 14:00 | Process 'svchost.exe' created the file 'LocalCache' 10 times. |
| 14:00 |