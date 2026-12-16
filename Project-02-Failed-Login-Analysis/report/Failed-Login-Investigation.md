# Project 02: Failed Login Analysis

## 1. Project Overview

- **Project:** Failed Login Analysis
- **Category:** SOC Analyst L1 / Blue Team
- **Operating System:** Windows 11
- **Log Source:** Windows Security Event Log
- **Event ID:** 4625 – An Account Failed to Log On

### Objective
The objective of this project is to investigate Windows failed login events and understand how a SOC Analyst identifies and interprets authentication failures.

## 2. Event Details

| Field | Observed Value |
|---|---|
| Event ID | 4625 |
| Description | An account failed to log on |
| Target Account | Local user account (redacted) |
| Logon Type | 2 – Interactive |
| Status | 0xC000006D |
| SubStatus | 0xC000006A |
| Failure Reason | Unknown user name or bad password |
| Process Name | svchost.exe |
| Source IP Address | 127.0.0.1 |

Personal username and computer details have been redacted for privacy.

## 3. Investigation Findings

1. Event ID 4625 records a failed logon attempt.
2. Logon Type 2 indicates an interactive logon.
3. Status code 0xC000006D indicates an authentication failure.
4. SubStatus 0xC000006A indicates an incorrect password.
5. The source address 127.0.0.1 is a loopback address.
6. A single failed logon event is not enough to confirm brute-force activity or malicious access.

### SOC Assessment

The observed event represents a failed local interactive authentication attempt. Further log correlation and investigation would be required before identifying suspicious activity or confirming a brute-force attempt.

## 4. Conclusion

This project provided practical experience in locating and analysing Windows Security Event ID 4625.

### Learning Outcomes

- Identified failed logon events in Windows Event Viewer.
- Understood Logon Type 2.
- Interpreted authentication status and substatus codes.
- Examined event details and XML data.
- Learned why evidence correlation is important in SOC investigations.

### Limitations

- The investigation is based on one observed failed logon event.
- Brute-force activity was not confirmed.
- Additional events and contextual evidence would be required for a broader investigation.