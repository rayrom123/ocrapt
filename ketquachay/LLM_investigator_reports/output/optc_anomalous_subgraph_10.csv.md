# Attack Report: Anomalous Activity Detected in optc_anomalous_subgraph_10.csv

## Summary of Attack Behavior

On September 25, 2019, at 13:45, the process `svchost.exe` exhibited suspicious behavior by reading multiple Python compiled files (`.pyc`) and other files, indicating potential reconnaissance or exploitation activities. The process continued to read additional files, including JSON documents, suggesting data manipulation or exfiltration attempts. 

At 13:46, `svchost.exe` initiated outbound communication to the IP address `10.20.2.66`, which could indicate a Command and Control (C2) communication attempt. The process also created threads and executed further file reads, which may suggest lateral movement or persistence mechanisms being established. 

This sequence of events aligns with the following APT stages:
- **Internal Reconnaissance**: Reading various files to gather information.
- **Command and Control**: Establishing communication with an external IP.
- **Lateral Movement**: Creating threads and executing additional processes.

## Table of Indicators of Compromise (IoCs)

| IoC                                   | Security Context                                                                                     |
|---------------------------------------|-----------------------------------------------------------------------------------------------------|
| svchost.exe                           | A legitimate Windows process; however, it is often exploited by malware for malicious activities.   |
| api.pyc                               | Potentially a component of a malicious application; requires further investigation.                 |
| alert.pyc                             | Could be part of a monitoring or alerting system; context-dependent on usage.                      |
| adapters.pyc                          | May indicate a component for interfacing with other systems; needs context for legitimacy.          |
| actions                                | Generic term; requires context to determine if it is part of a legitimate application or malicious. |
| action_chains.pyc                     | Could be part of a scripting or automation tool; context-dependent.                                 |
| action_builder.pyc                    | Potentially used for building actions in a script; requires further analysis.                      |
| _win32sysloader.pyd                   | A legitimate Windows system loader; however, it can be exploited by malware.                       |
| _fontdata_widths_helvetica.pyc       | Likely a font-related file; context-dependent on its usage.                                        |
| _strptime.pyc                         | A standard library file; generally legitimate but can be exploited in certain contexts.            |
| _parseaddr.pyc                        | Part of email parsing; context-dependent on its usage.                                             |
| _internal_utils.pyc                   | Could be a utility file; requires context for legitimacy.                                          |
| _fontdata_widths_zapfdingbats.pyc    | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_timesitalic.pyc      | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_timesbolditalic.pyc  | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_timesbold.pyc        | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_symbol.pyc           | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_helveticaoblique.pyc | Font-related file; generally benign but context-dependent.                                         |
| _fontdata_widths_helveticabold.pyc   | Font-related file; generally benign but context-dependent.                                         |
| _version.pyc                          | Typically indicates versioning; context-dependent on its usage.                                    |
| win32gui.pyd                          | A legitimate Windows GUI library; however, it can be exploited by malware.                        |
| win32con.pyc                          | A legitimate Windows constants library; context-dependent on its usage.                            |
| win32comext                           | Part of the Windows COM interface; generally legitimate but can be exploited.                      |
| win32api.pyd                          | A legitimate Windows API library; however, it can be exploited by malware.                        |
| webelement.pyc                        | Likely part of a web automation framework; context-dependent on its usage.                         |
| uuid.pyc                              | A standard library for generating unique identifiers; generally legitimate.                        |
| util.pyc                              | Generic utility file; requires context for legitimacy.                                            |
| NodeFilter.pyc                        | Part of DOM manipulation; context-dependent on its usage.                                          |
| win32com                              | A legitimate Windows COM interface; context-dependent on its usage.                                |
| CONF                                  | Generic term; requires context to determine if it is part of a legitimate application or malicious. |
| MySQL_python-1.2.5-py2.7.egg-info    | Indicates a Python MySQL library; generally legitimate but can be exploited.                       |
| EGG-INFO                              | Metadata for Python packages; context-dependent on its usage.                                      |

## Chronological Log of Actions

### 2019-09-25 13:45
- `svchost.exe` READ the file: `dynamic.pyc`
- `svchost.exe` READ the file: `domreg.pyc`
- `svchost.exe` READ the file: `contrib`
- `svchost.exe` READ the file: `dircache.pyc`
- `svchost.exe` READ the file: `desired_capabilities.pyc`
- `svchost.exe` READ the file: `decoder.pyc`
- `svchost.exe` READ the file: `decimal.pyc`
- `svchost.exe` READ the file: `debug.pyc`
- `svchost.exe` READ the file: `dateandtime.pyc`
- `svchost.exe` READ the file: `datatypes.pyc`
- `svchost.exe` READ the file: `cryptography-2.3.1.dist-info`
- `svchost.exe` READ the file: `core.pyc`
- `svchost.exe` READ the file: `cookies.pyc`
- `svchost.exe` READ the file: `dns`

### 2019-09-25 13:46
- `svchost.exe` MESSAGE_OUTBOUND the flow: `10.20.2.66` (4 times)
- `svchost.exe` REMOTE_CREATE a thread (2 times)
- `svchost.exe` START_OUTBOUND the flow: `10.20.2.66`
- `svchost.exe` READ the file: `word_documents_content_instance.json`
- `svchost.exe` READ the file: `word_documents_content.json`
- `svchost.exe` READ the file: `win32com`
- `svchost.exe` READ the file: `util.pyc`
- `svchost.exe` READ the file: `genpy.pyc`
- `svchost.exe` READ the file: `client`
- `svchost.exe` READ the file: `_Font.pyc`
- `svchost.exe` READ the file: `_Document.pyc`
- `svchost.exe` READ the file: `__init__.pyc`
- `svchost.exe` READ the file: `_Application.pyc`
- `svchost.exe` READ the file: `word_documents_content`
- `svchost.exe` READ the file: `Windows.pyc`
- `svchost.exe` READ the file: `Selection.pyc`
- `svchost.exe` READ the file: `Range.pyc`
- `svchost.exe` READ the file: `Paragraphs.pyc`
- `svchost.exe` READ the file: `ParagraphFormat.pyc` 

This report highlights the suspicious activities associated with the `svchost.exe` process and outlines the potential risks associated with the identified IoCs. Further investigation is recommended to assess the full scope of the incident and mitigate any potential threats.