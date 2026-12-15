
# Project 01: Windows Event ID 4688 Analysis

## 1. Objective
To understand Windows process creation monitoring using Event ID 4688 and identify process relationships that may require investigation.

## 2. Tools Used
- Windows 11
- Event Viewer
- Local Security Policy
- Python 3
- GitHub Codespaces

## 3. Practical Steps
1. Opened Windows Event Viewer.
2. Checked Security logs for Event ID 4688.
3. Enabled Audit Process Creation with Success auditing.
4. Generated a process creation event.
5. Reviewed the process name, parent process and integrity level.
6. Created a Python script to analyse simulated process records.

## 4. Observed Event
- Event ID: 4688
- New Process: mmc.exe
- Parent Process: explorer.exe
- User: LOCAL_USER
- Integrity Level: Medium
- Command Line: Not recorded in the inspected event

## 5. Analysis
The observed MMC process was consistent with the administrative activity performed during the lab.

A separate simulated example, Word launching PowerShell, was marked for further investigation. This pattern alone does not confirm malicious activity.

## 6. Key Learnings
- Event ID 4688 records process creation.
- Parent-child relationships provide useful investigation context.
- Command-line information may not always be available.
- Suspicious activity requires additional evidence.

## 7. Limitations
The Python script uses simulated records. It does not automatically read Windows Event Logs or confirm malware.

## 8. Conclusion
This practical introduced process creation monitoring and basic SOC investigation reasoning using Windows Event ID 4688.
