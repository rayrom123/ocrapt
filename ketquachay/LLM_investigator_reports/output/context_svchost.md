# Attack Report: Context of svchost.exe Activity

## Summary of Attack Behavior

On September 25, 2019, at 09:20, the process `svchost.exe` exhibited suspicious behavior by reading multiple Python compiled files (`.pyc`) and various system DLLs. This activity suggests potential malicious intent, possibly related to the Initial Compromise stage of an Advanced Persistent Threat (APT) attack. The reading of numerous files, including those associated with Python scripts, indicates an attempt to execute or analyze code that could facilitate further exploitation or reconnaissance.

Additionally, the outbound message flow to the IP address `10.20.2.66` indicates potential Command and Control (C2) communication, suggesting that the attacker may be attempting to establish a connection for further instructions or data exfiltration.

## Table of IoCs Detected

| IoC                             | Security Context                                                                                     |
|---------------------------------|-----------------------------------------------------------------------------------------------------|
| svchost.exe                     | A legitimate Windows process, often exploited by malware to execute malicious payloads.            |
| blockfeeder.pyc                 | A compiled Python file; could be part of a malicious script or tool used for exploitation.         |
| boxstuff.pyc                    | A compiled Python file; potential for malicious use in data manipulation or exfiltration.          |
| build.pyc                       | A compiled Python file; may indicate a build process for malicious software.                        |
| by.pyc                          | A compiled Python file; could be part of a malicious script.                                       |
| cElementTree.pyc                | A compiled Python file; may be used in XML processing, potentially exploited for data parsing.    |
| config.pyc                      | A compiled Python file; could contain configuration settings for malicious operations.              |
| calling.pyc                     | A compiled Python file; may indicate function calls in a malicious script.                         |
| canvas.pyc                      | A compiled Python file; could be used for graphical operations, potentially exploited for C2.     |
| certifi                         | A legitimate package for SSL certificate validation; could be exploited if modified.               |
| certs.pyc                       | A compiled Python file; may relate to certificate handling, potentially exploited for C2.         |
| cffi-1.11.5.dist-info           | A legitimate package for C Foreign Function Interface; could be exploited if modified.             |
| cgi.pyc                         | A compiled Python file; may be used for web-based attacks.                                         |
| char.pyc                        | A compiled Python file; could be part of a malicious script.                                       |
| chrome                          | A legitimate web browser; could be exploited for phishing or malicious downloads.                   |
| client                          | A generic term; context needed to determine legitimacy.                                            |
| cmd.exe                         | A legitimate command-line interpreter; often exploited for executing malicious commands.            |
| colors.pyc                      | A compiled Python file; may be used for output formatting, potentially exploited in scripts.      |
| command.pyc                     | A compiled Python file; could indicate command execution in a malicious context.                   |
| common                          | A generic term; context needed to determine legitimacy.                                            |
| compat                          | A generic term; context needed to determine legitimacy.                                            |
| calendar.pyc                    | A compiled Python file; may be used for scheduling tasks, potentially exploited for malicious use.|
| ASCII.PYC                       | A compiled Python file; could be part of a malicious script.                                       |
| CLSIDToClass.pyc                | A compiled Python file; may relate to COM object handling, potentially exploited for persistence.  |
| COMCTL32.dll                    | A legitimate Windows library; could be exploited if modified.                                      |
| CONF                            | A generic term; context needed to determine legitimacy.                                            |
| CRYPTSP.dll                     | A legitimate Windows library for cryptographic services; could be exploited if modified.           |
| ConfigParser.pyc                | A compiled Python file; may be used for configuration management, potentially exploited.           |
| DNSAPI.dll                      | A legitimate Windows library for DNS resolution; could be exploited if modified.                   |
| EGG-INFO                        | A metadata directory for Python packages; context needed to determine legitimacy.                  |
| ELEMENTPATH.PYC                 | A compiled Python file; may be used for XPath processing, potentially exploited for data access.  |
| ELEMENTTREE.PYC                 | A compiled Python file; may be used for XML processing, potentially exploited for data access.    |
| IPHLPAPI.DLL                    | A legitimate Windows library for IP helper functions; could be exploited if modified.              |
| MANTRA                          | A generic term; context needed to determine legitimacy.                                            |
| MPR.DLL                         | A legitimate Windows library for multiprotocol routing; could be exploited if modified.           |
| MSIMG32.dll                     | A legitimate Windows library for image processing; could be exploited if modified.                 |
| 10.20.2.66                      | An external IP address; potential C2 server for data exfiltration or further commands.            |

## Chronological Log of Actions

- **09:20**: `svchost.exe` READ the file: `blockfeeder.pyc`
- **09:20**: `svchost.exe` READ the file: `boxstuff.pyc`
- **09:20**: `svchost.exe` READ the file: `build.pyc`
- **09:20**: `svchost.exe` READ the file: `by.pyc`
- **09:20**: `svchost.exe` READ the file: `cElementTree.pyc`
- **09:20**: `svchost.exe` READ the file: `config.pyc`
- **09:20**: `svchost.exe` READ the file: `calling.pyc`
- **09:20**: `svchost.exe` READ the file: `canvas.pyc`
- **09:20**: `svchost.exe` READ the file: `certifi`
- **09:20**: `svchost.exe` READ the file: `certs.pyc`
- **09:20**: `svchost.exe` READ the file: `cffi-1.11.5.dist-info`
- **09:20**: `svchost.exe` READ the file: `cgi.pyc`
- **09:20**: `svchost.exe` READ the file: `char.pyc`
- **09:20**: `svchost.exe` READ the file: `chrome`
- **09:20**: `svchost.exe` READ the file: `client`
- **09:20**: `svchost.exe` READ the file: `cmd.exe`
- **09:20**: `svchost.exe` READ the file: `colors.pyc`
- **09:20**: `svchost.exe` READ the file: `command.pyc`
- **09:20**: `svchost.exe` READ the file: `common`
- **09:20**: `svchost.exe` READ the file: `compat`
- **09:20**: `svchost.exe` READ the file: `calendar.pyc`
- **09:20**: `svchost.exe` READ the file: `ASCII.PYC`
- **09:20**: `svchost.exe` READ the file: `CLSIDToClass.pyc`
- **09:20**: `svchost.exe` READ the file: `COMCTL32.dll`
- **09:20**: `svchost.exe` READ the file: `CONF`
- **09:20**: `svchost.exe` READ the file: `CRYPTSP.dll`
- **09:20**: `svchost.exe` READ the file: `ConfigParser.pyc`
- **09:20**: `svchost.exe` READ the file: `DNSAPI.dll`
- **09:20**: `svchost.exe` READ the file: `EGG-INFO`
- **09:20**: `svchost.exe` READ the file: `ELEMENTPATH.PYC`
- **09:20**: `svchost.exe` READ the file: `ELEMENTTREE.PYC`
- **09:20**: `svchost.exe` READ the file: `IPHLPAPI.DLL`
- **09:20**: `svchost.exe` READ the file: `MANTRA`
- **09:20**: `svchost.exe` READ the file: `MPR.DLL`
- **09:20**: `svchost.exe` READ the file: `MSIMG32.dll`
- **09:20**: `svchost.exe` MESSAGE_OUTBOUND the flow: `10.20.2.66`

This report highlights the suspicious activities associated with `svchost.exe`, indicating potential malicious behavior that warrants further investigation.