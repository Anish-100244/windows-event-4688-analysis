# Project 03: SIEM Alert Investigation – Possible Password Spraying

## 1. Project Overview
This project demonstrates a basic SOC alert investigation using a simulated SIEM security alert.

The objective is to validate suspicious login activity, investigate affected accounts and source IP information, assess potential risk, and document findings.

## 2. Alert Details

| Field | Observation |
|---|---|
| Alert Type | Multiple Failed Logins |
| Event ID | 4625 |
| Failed Login Attempts | 20 |
| Target Accounts | 4 |
| Time Window | 3 minutes |
| Source IP | Previously unseen |
| Successful Login | One successful login found during follow-up investigation |

## 3. Initial Assessment

Multiple failed login attempts were observed across four different accounts within a three-minute window.

This pattern may indicate possible password spraying activity.

A successful login was also identified during follow-up investigation. The account holder reported that they did not perform this login.

## 4. Investigation Steps

### Step 1: Alert Validation
- Verify all 20 failed login events in the original logs.
- Confirm their timestamps.
- Check whether the events occurred within three minutes.

### Step 2: Account Investigation
- Identify the four affected accounts.
- Review authentication history.
- Check whether the attempts originated from the same source IP.

### Step 3: Source IP Investigation
- Check approximate IP geolocation.
- Review IP reputation using threat-intelligence sources.
- Check for known VPN or proxy associations.
- Review historical activity in available organisation logs.

### Step 4: Successful Login Investigation
- Identify the account associated with the successful login.
- Check its timestamp, source IP and device details.
- Verify the activity with the account holder.
- Review related authentication events.

## 5. Findings

- Multiple failed login attempts were observed across four accounts.
- The source IP was previously unseen in the available logs.
- A successful login was identified during follow-up investigation.
- The account holder denied performing that login.
- Possible unauthorised account access requires urgent investigation.

## 6. Recommended Response

1. Preserve relevant authentication logs and timestamps.
2. Escalate the incident to the senior SOC Analyst or Incident Response Team.
3. Follow the organisation's approved containment procedure.
4. Assess the affected account and systems.
5. Document all findings and response actions.

## 7. Conclusion

The observed activity indicates a possible password spraying attempt followed by a potentially unauthorised successful login.

The incident requires urgent investigation and escalation. Final severity should be determined using the confirmed evidence, business impact and organisational incident response policy.

## 8. Skills Practised
- SIEM Alert Investigation
- Windows Event ID 4625 Analysis
- Authentication Log Analysis
- IP Investigation
- Password Spraying Indicators
- Evidence Preservation
- Incident Documentation

**Note:** This is a simulated learning exercise. No real organisation or production security incident was investigated.