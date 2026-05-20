# Attack Report: Anomalous Activity Detected in svchost.exe

## Summary of Attack Behavior

On September 25, 2019, at 14:21, a series of actions were executed by the process `svchost.exe`, indicating potential anomalous behavior. The process loaded multiple modules, which are typically associated with legitimate Windows operations, but their simultaneous loading raises concerns about possible exploitation or misuse. The actions taken during this incident suggest a focus on internal reconnaissance and potential privilege escalation, as `svchost.exe` is a critical system process that can be leveraged for various malicious activities.

The key events include:
- Loading of numerous DLL modules, including `windows.storage.dll`, `shell32.dll`, and `gdi32full.dll`, which are essential for Windows operations but can also be exploited by attackers to execute malicious payloads.
- Reading of the file `tzres.dll.mui`, which may indicate an attempt to manipulate time zone settings or related configurations.
- The repeated loading of `svchost.exe` itself suggests a self-referential behavior that could be indicative of lateral movement or persistence mechanisms.

Given the nature of the actions, this incident may fall under the stages of **Internal Reconnaissance** and **Privilege Escalation** within the APT lifecycle.

## Table of IoCs Detected

| IoC                                      | Security Context                                                                                     |
|------------------------------------------|-----------------------------------------------------------------------------------------------------|
| svchost.exe                              | A legitimate Windows process responsible for managing system services; often targeted for exploitation. |
| tzres.dll.mui                            | A resource file for time zone settings; legitimate but can be manipulated for malicious purposes.     |
| winnsi.dll                               | A Windows networking DLL; legitimate but can be exploited for network-related attacks.                |
| windows.storage.dll                       | A core Windows storage module; legitimate but can be used to access sensitive data.                   |
| shell32.dll                              | A critical Windows shell module; often targeted for privilege escalation and command execution.       |
| gdi32full.dll                            | A graphics device interface module; legitimate but can be exploited for graphical manipulation.       |
| userenv.dll                              | A user environment DLL; legitimate but can be used to manipulate user profiles and settings.          |
| IERTUTIL.DLL                            | A utility for Internet Explorer; legitimate but can be exploited for web-based attacks.               |
| WININET.DLL                              | A Windows Internet API; legitimate but can be used for network communications in attacks.            |
| WINHTTP.DLL                              | A Windows HTTP Services module; legitimate but can be exploited for web requests and data exfiltration. |
| EDGEMANAGER.DLL                          | Related to Microsoft Edge; legitimate but can be exploited for browser-based attacks.                |
| EDGEHTML.DLL                             | The rendering engine for Microsoft Edge; legitimate but can be targeted for web vulnerabilities.     |
| D3D11.DLL                                | A Direct3D module; legitimate but can be exploited for graphics-related attacks.                      |
| XmlLite.dll                              | A lightweight XML parser; legitimate but can be used to manipulate XML data in attacks.              |
| apphelp.dll                              | A module for application compatibility; legitimate but can be exploited to bypass security checks.   |
| combase.dll                              | A COM base module; legitimate but can be used for inter-process communication in attacks.            |
| logoncli.dll                             | A logon client module; legitimate but can be exploited for credential theft.                         |
| powrprof.dll                             | A power profile module; legitimate but can be used to manipulate power settings for persistence.     |
| ole32.dll                                | A core OLE module; legitimate but can be exploited for object linking and embedding attacks.         |
| oleaut32.dll                             | An OLE automation module; legitimate but can be used for automation-related exploits.                 |
| mswsock.dll                              | A Windows Sockets module; legitimate but can be exploited for network communication attacks.         |
| devobj.dll                               | A device object module; legitimate but can be used to manipulate device drivers.                     |
| dwmapi.dll                               | A Desktop Window Manager API; legitimate but can be exploited for graphical manipulation.            |
| webplatstorageserver.dll                 | A web platform storage server module; legitimate but can be exploited for web data access.           |
| userdatatypeshelperutil.dll              | A utility for user data types; legitimate but can be used for data manipulation in attacks.         |
| shellCommonCommonProxyStub.dll           | A common proxy stub for shell operations; legitimate but can be exploited for command execution.     |
| Windows.UI.WINMD                         | A Windows UI module; legitimate but can be exploited for UI manipulation.                            |
| Windows.Graphics.dll                     | A graphics module; legitimate but can be exploited for graphical attacks.                            |
| Windows.Cortana.ProxyStub.dll            | A proxy for Cortana; legitimate but can be exploited for voice command manipulation.                 |
| Windows.ApplicationModel.Background.TimeBroker.dll | A background task broker; legitimate but can be exploited for task scheduling attacks.              |
| Windows.ApplicationModel.Background.SystemEventsBroker.dll | A system events broker; legitimate but can be exploited for event manipulation.                     |
| WinTypes.dll                             | A Windows types module; legitimate but can be exploited for type manipulation in attacks.            |
| WS2_32.DLL                               | A Windows Sockets 2 API; legitimate but can be exploited for network communication attacks.          |
| WINDOWS.WEB.WINMD                        | A web module; legitimate but can be exploited for web-based attacks.                                |
| WINDOWS.WEB.DLL                          | A web-related DLL; legitimate but can be exploited for web vulnerabilities.                          |
| WINDOWS.UI.DLL                           | A UI-related DLL; legitimate but can be exploited for UI manipulation.                              |
| WINDOWS.UI.CORE.TEXTINPUT.DLL           | A text input module; legitimate but can be exploited for input manipulation.                        |
| WINDOWS.SYSTEM.WINMD                     | A system module; legitimate but can be exploited for system-level attacks.                          |
| WINDOWS.STORAGE.WINMD                    | A storage module; legitimate but can be exploited for data access.                                  |
| WINDOWS.SECURITY.AUTHENTICATION.ONLINEID.DLL | A security authentication module; legitimate but can be exploited for credential theft.            |
| WINDOWS.MEDIA.SPEECH.DLL                 | A speech module; legitimate but can be exploited for voice command manipulation.                     |
| WINDOWS.GLOBALIZATION.FONTGROUPS.DLL     | A font groups module; legitimate but can be exploited for font-related attacks.                      |
| WINDOWS.FOUNDATION.WINMD                 | A foundation module; legitimate but can be exploited for foundational attacks.                       |
| USERENV.DLL                              | A user environment module; legitimate but can be exploited for user profile manipulation.            |
| USERDATATYPEHELPERUTIL.DLL              | A user data type utility; legitimate but can be exploited for data manipulation.                    |
| URLMON.DLL                               | A URL monitoring module; legitimate but can be exploited for web-based attacks.                     |
| UIAnimation.dll                          | A UI animation module; legitimate but can be exploited for UI manipulation.                         |
| tzres.dll.mui                            | A time zone resource file; legitimate but can be manipulated for time-related attacks.              |

## Chronological Log of Actions

| Time (UTC)         | Action                                                                 |
|---------------------|------------------------------------------------------------------------|
| 2019-09-25 14:21    | svchost.exe LOAD the module: WINDOWS.UI.WINMD                         |
| 2019-09-25 14:21    | svchost.exe READ the file: tzres.dll.mui                               |
| 2019-09-25 14:21    | svchost.exe OPEN the process: svchost.exe                              |
| 2019-09-25 14:21    | svchost.exe LOAD the module: winnsi.dll                                |
| 2019-09-25 14:21    | svchost.exe LOAD the module: windows.storage.dll                       |
| 2019-09-25 14:21    | svchost.exe LOAD the module: windows.cortana.pal.desktop.dll          |
| 2019-09-25 14:21    | svchost.exe LOAD the module: win32u.dll                                |
| 2019-09-25 14:21    | svchost.exe LOAD the module: webplatstorageserver.dll                 |
| 2019-09-25 14:21    | svchost.exe LOAD the module: usermgrcli.dll                            |
| 2019-09-25 14:21    | svchost.exe LOAD the module: srpapi.dll                                |
| 2019-09-25 14:21    | svchost.exe LOAD the module: shlwapi.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: XmlLite.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: shell32.DLL                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: profapi.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: powrprof.dll                              |
| 2019-09-25 14:21    | svchost.exe LOAD the module: oleaut32.dll                              |
| 2019-09-25 14:21    | svchost.exe LOAD the module: ole32.dll                                 |
| 2019-09-25 14:21    | svchost.exe LOAD the module: nsi.dll                                    |
| 2019-09-25 14:21    | svchost.exe LOAD the module: mswsock.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: logoncli.dll                              |
| 2019-09-25 14:21    | svchost.exe LOAD the module: gdi32full.dll                             |
| 2019-09-25 14:21    | svchost.exe LOAD the module: dwmapi.dll                                |
| 2019-09-25 14:21    | svchost.exe LOAD the module: combase.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: apphelp.dll                               |
| 2019-09-25 14:21    | svchost.exe LOAD the module: shellCommonCommonProxyStub.dll            |
| 2019-09-25 14:21    | svchost.exe LOAD the module: IERTUTIL.DLL                             |
| 2019-09-25 14:21    | svchost.exe LOAD the module: GDI32.DLL                                 |
| 2019-09-25 14:21    | svchost.exe LOAD the module: EDGEMANAGER.DLL                           |
| 2019-09-25 14:21    | svchost.exe LOAD the module: EDGEHTML.DLL                              |
| 2019-09-25 14:21    | svchost.exe LOAD the module: DXGI.DLL                                  |
| 2019-09-25 14:21    | svchost.exe LOAD the module: DEVOBJ.dll                                 |
| 2019-09-25 14:21    | svchost.exe LOAD the module: DCOMP.DLL                                 |
| 2019-09-25 14:21    | svchost.exe LOAD the module: D3D11.DLL                                 |