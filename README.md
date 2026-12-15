
# Windows Event ID 4688 - Process Creation Analysis

## Project Overview
This beginner-level cybersecurity project explores Windows Event ID 4688, which records process creation events.

## Objective
Understand how a SOC analyst can review process names and parent-child process relationships to identify activity that may need further investigation.

## Tools Used
- Windows 11
- Windows Event Viewer
- Local Security Policy
- Python 3
- GitHub Codespaces

## Practical Work
- Enabled Audit Process Creation.
- Generated and reviewed Event ID 4688.
- Examined process and parent process information.
- Created a Python script to analyse simulated process records.

## Python Script
The `analyze_4688.py` script checks simulated process relationships and assigns a basic assessment.

## Important Learning
A suspicious process relationship is an indicator, not proof of malware. Additional logs and context are required before reaching a conclusion.

## Project Limitations
- Uses simulated process records in the Python script.
- Does not perform malware detection.
- Does not automatically parse Windows Event Viewer logs.

## Project Status
Beginner-level practical project. Further improvements are planned.
