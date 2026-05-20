# Attack Report: Anomalous Activity Detected

## Summary of Attack Behavior

On September 25, 2019, at 10:28 AM, the process `svchost.exe` exhibited suspicious behavior by loading multiple modules, including `cKfGW.exe`, which is not a standard Windows component. This activity suggests potential malicious intent, possibly indicating an Initial Compromise stage of an APT attack. The process also initiated an outbound connection to the external IP address `53.192.68.50`, which raises concerns about Command and Control (C2) communication. The logs indicate that the process continued to load various legitimate system modules, which could be an attempt to blend in with normal system operations. At 10:39 AM, the process terminated a thread, which may indicate an attempt to cover tracks or clean up after executing its malicious payload.

## Table of IoCs Detected

| IoC                | Security Context                                                                                     |
|--------------------|-----------------------------------------------------------------------------------------------------|
| 53.192.68.50       | An external IP address that may be associated with C2 infrastructure. High likelihood of exploitation. |
| cKfGW.exe          | An executable file that is not a standard Windows component. High likelihood of being a malicious payload. |
| SRVCLI.DLL         | A legitimate Windows DLL used for server client communication. However, its usage in this context is suspicious. |

## Chronological Log of Actions

| Time (UTC)         | Action Description                                                                                  |
|--------------------|-----------------------------------------------------------------------------------------------------|
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `cryptbase.dll`                                                    |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `bcryptprimitives.dll`                                             |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `apphelp.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `advapi32.dll`                                                    |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `KernelBase.dll`                                                  |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `cKfGW.exe`                                                       |
| 2019-09-25 10:28   | `svchost.exe` START_OUTBOUND the flow: `53.192.68.50`                                            |
| 2019-09-25 10:28   | `svchost.exe` READ the file: `SRVCLI.DLL`                                                        |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `wsock32.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `ws2_32.dll`                                                      |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `wow64win.dll`                                                    |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `wow64cpu.dll`                                                    |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `wow64.dll`                                                        |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `winmmbase.dll`                                                   |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `nsi.dll`                                                          |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `wininet.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `winhttp.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `sspicli.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `srvcli.dll`                                                      |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `sechost.dll`                                                     |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `rsaenh.dll`                                                      |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `ntdll.dll`                                                       |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `netutils.dll`                                                    |
| 2019-09-25 10:28   | `svchost.exe` LOAD the module: `winmm.dll`                                                       |
| 2019-09-25 10:39   | `svchost.exe` TERMINATE a thread                                                                   |

This report highlights the suspicious activities associated with the `svchost.exe` process, indicating potential malicious behavior that warrants further investigation.