# Attack Report: Anomalous Activity Detected in svchost.exe

## Summary of Attack Behavior

On September 25, 2019, at 13:46, the process `svchost.exe` exhibited suspicious outbound network activity, communicating with three external IP addresses: `142.20.61.130`, `8.8.4.4`, and `8.8.8.8`. This behavior suggests potential command and control (C2) communication, indicative of the **Command and Control** stage of an APT attack.

Subsequent actions at 13:47 involved multiple file operations, including reading, creating, and deleting files associated with Safe Browsing features. The creation of files such as `Safe Browsing Download Whitelist_new` and `Safe Browsing Bloom_new` indicates an attempt to manipulate browser security settings, which could be part of a strategy to maintain persistence or facilitate data exfiltration.

The logs also show repeated deletions of files, including `JumpListIconsOld`, which may suggest an effort to cover tracks or remove traces of malicious activity. The actions taken by `svchost.exe` during this timeframe raise concerns about potential exploitation of the system and unauthorized access to sensitive data.

## Table of IoCs Detected

| IoC                                           | Security Context                                                                                     |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------|
| 142.20.61.130                                 | External IP address; potential C2 server.                                                          |
| 8.8.4.4                                       | Google Public DNS; legitimate but could be exploited for DNS tunneling.                           |
| 8.8.8.8                                       | Google Public DNS; legitimate but could be exploited for DNS tunneling.                           |
| 5f7b5f1e01b83767.automaticDestinations-ms     | System file related to Windows task management; could be manipulated for persistence.              |
| JumpListIconsOld                              | Temporary file; frequent deletion may indicate an attempt to cover tracks.                         |
| Safe Browsing Download Whitelist_new          | File related to browser security; creation and deletion suggest manipulation of security settings.  |
| Safe Browsing Download_new                     | File related to browser security; creation and deletion suggest manipulation of security settings.  |
| Safe Browsing Bloom_new                        | File related to browser security; creation suggests potential exploitation of browsing data.        |
| 5d696d521de238c3.customDestinations-ms~RFf71df6.TMP | Temporary file; could be used for malicious purposes during the attack.                            |
| 5d696d521de238c3.customDestinations-ms~RFf6a8a7.TMP | Temporary file; could be used for malicious purposes during the attack.                            |
| Safe Browsing Extension Blacklist_new         | File related to browser security; creation and deletion suggest manipulation of security settings.  |
| Safe Browsing IP Blacklist_new                | File related to browser security; creation and deletion suggest manipulation of security settings.  |
| Safe Browsing Inclusion Whitelist_new         | File related to browser security; creation and deletion suggest manipulation of security settings.  |
| Safe Browsing UwS List_new                    | File related to browser security; creation and deletion suggest manipulation of security settings.  |

## Chronological Log of Actions

### September 25, 2019

- **13:46**
  - `svchost.exe` MESSAGE_OUTBOUND to `142.20.61.130`
  - `svchost.exe` MESSAGE_OUTBOUND to `8.8.4.4`
  - `svchost.exe` MESSAGE_OUTBOUND to `8.8.8.8`

- **13:47**
  - `svchost.exe` OPEN_INBOUND (2 times)
  - `svchost.exe` READ file: `5f7b5f1e01b83767.automaticDestinations-ms` (2 times)
  - `svchost.exe` DELETE file: `JumpListIconsOld` (2 times)
  - `svchost.exe` CREATE file: `Safe Browsing Download Whitelist_new`
  - `svchost.exe` CREATE file: `Safe Browsing Download_new`
  - `svchost.exe` CREATE file: `Safe Browsing Bloom_new`
  - `svchost.exe` CREATE file: `5d696d521de238c3.customDestinations-ms~RFf71df6.TMP`
  - `svchost.exe` CREATE file: `5d696d521de238c3.customDestinations-ms~RFf6a8a7.TMP`
  - `svchost.exe` DELETE file: `Safe Browsing Download_new`
  - `svchost.exe` DELETE file: `Safe Browsing Download Whitelist_new`
  - `svchost.exe` DELETE file: `Safe Browsing Extension Blacklist_new`
  - `svchost.exe` DELETE file: `Safe Browsing Bloom_new`
  - `svchost.exe` DELETE file: `Safe Browsing IP Blacklist_new`
  - `svchost.exe` DELETE file: `Safe Browsing Inclusion Whitelist_new`
  - `svchost.exe` DELETE file: `Safe Browsing UwS List_new`
  - `svchost.exe` DELETE file: `5d696d521de238c3.customDestinations-ms~RFf71df6.TMP`
  - `svchost.exe` RENAME file: `5d696d521de238c3.customDestinations-ms~RFf71df6.TMP`
  - `svchost.exe` DELETE file: `5d696d521de238c3.customDestinations-ms~RFf6a8a7.TMP`
  - `svchost.exe` CREATE file: `Safe Browsing Inclusion Whitelist_new`
  - `svchost.exe` CREATE file: `Safe Browsing UwS List_new`
  - `svchost.exe` CREATE file: `Safe Browsing IP Blacklist_new`
  - `svchost.exe` CREATE file: `Safe Browsing Extension Blacklist_new`

- **13:48**
  - `svchost.exe` OPEN_INBOUND (2 times)
  - `svchost.exe` DELETE file: `JumpListIconsOld` (2 times) 

This report highlights the suspicious activities associated with `svchost.exe`, indicating potential malicious intent and the need for further investigation and remediation.