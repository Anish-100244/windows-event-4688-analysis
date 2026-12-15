
"""
Windows Event ID 4688 - Basic Process Analysis

Learning project using simulated process data.
This script identifies selected process relationships
that may require further investigation.
"""

def analyze_process(process_name, parent_process):
    process = process_name.lower()
    parent = parent_process.lower()

    print("\n=== Process Investigation ===")
    print(f"Process Name: {process_name}")
    print(f"Parent Process: {parent_process}")

    if process == "powershell.exe" and parent == "winword.exe":
        print("Assessment: SUSPICIOUS")
        print("Reason: Word launched PowerShell.")
        print("Next Step: Investigate additional evidence.")

    elif process == "mmc.exe" and parent == "explorer.exe":
        print("Assessment: NO IMMEDIATE SUSPICIOUS PATTERN")
        print("Reason: This relationship can occur during normal activity.")

    else:
        print("Assessment: NEEDS REVIEW")
        print("Reason: More context is required.")

    print("Note: This script does not confirm malware.")


# Simulated Event ID 4688 records
events = [
    {
        "process": "mmc.exe",
        "parent": "explorer.exe"
    },
    {
        "process": "powershell.exe",
        "parent": "winword.exe"
    },
    {
        "process": "notepad.exe",
        "parent": "explorer.exe"
    }
]

for event in events:
    analyze_process(event["process"], event["parent"])
