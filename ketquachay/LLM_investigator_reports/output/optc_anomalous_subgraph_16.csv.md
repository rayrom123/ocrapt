# Attack Report: Anomalous Activity Detected

## Summary of Attack Behavior

On September 25, 2019, a series of anomalous log events were recorded, indicating potential malicious activity involving the external IP addresses 142.20.61.132, 142.20.61.131, and 142.20.56.52. The logs show a pattern of repeated inbound and outbound messages, suggesting a possible Command and Control (C2) operation. 

Key events include:
- **14:32**: Multiple outbound messages were sent to 142.20.61.132 (12 times) and inbound messages received from 142.20.56.52 (12 times).
- **14:33**: Continued outbound messages to both 142.20.61.132 (12 times) and 142.20.61.131 (2 times), with inbound messages from 142.20.56.52 (12 times).
- **14:34 to 14:38**: The pattern of outbound messages to 142.20.61.132 and 142.20.61.131 persisted, alongside consistent inbound messages from 142.20.56.52.

This behavior is indicative of the **Command and Control** stage of an APT attack, where the attacker maintains communication with compromised systems.

## Table of IoCs Detected

| IoC              | Security Context                                                                 |
|------------------|----------------------------------------------------------------------------------|
| 142.20.61.132    | An external IP address frequently contacted, potentially a C2 server. High likelihood of exploitation. |
| 142.20.61.131    | Another external IP address involved in outbound communications. Moderate likelihood of exploitation. |
| 142.20.56.52     | An external IP address receiving inbound messages, possibly a compromised system or a legitimate service. High likelihood of exploitation. |

## Chronological Log of Actions

| Timestamp          | Action                                                                 |
|--------------------|------------------------------------------------------------------------|
| 2019-09-25 14:32   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:32   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:32   | Outbound: 142.20.61.131 (3 times)                                     |
| 2019-09-25 14:33   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:33   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:33   | Outbound: 142.20.61.131 (2 times)                                     |
| 2019-09-25 14:34   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:34   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:34   | Outbound: 142.20.61.131 (3 times)                                     |
| 2019-09-25 14:35   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:35   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:35   | Outbound: 142.20.61.131 (3 times)                                     |
| 2019-09-25 14:36   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:36   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:36   | Outbound: 142.20.61.131 (3 times)                                     |
| 2019-09-25 14:37   | Outbound: 142.20.61.132 (12 times)                                    |
| 2019-09-25 14:37   | Inbound: 142.20.56.52 (12 times)                                      |
| 2019-09-25 14:37   | Outbound: 142.20.61.131 (3 times)                                     |
| 2019-09-25 14:38   | Outbound: 142.20.61.132                                                |
| 2019-09-25 14:38   | Inbound: 142.20.56.52                                                  |

This report highlights the potential malicious activity and the need for further investigation into the identified IP addresses and their associated behaviors.