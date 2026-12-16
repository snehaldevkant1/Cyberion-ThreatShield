# Hunt 02: Hidden PowerShell Execution

- Hypothesis: Hidden PowerShell launched with execution-policy bypass may indicate suspicious script execution.
- ATT&CK: T1059.001 — PowerShell
- Dataset: APT29 Day 1 host JSON file.
- Method: Reviewed the five matches from the Hidden PowerShell With Execution Policy Bypass rule and correlated their process IDs and parent process GUIDs.
- Findings: Record #6930 shows PowerShell PID 2976 launched hidden with execution-policy bypass. Its command line extracts code from `monkey.png` and executes it. Four other matches are child-process events linked to PID 2976, not separate PowerShell launches. The process is also linked to the LSASS events documented in Case 01.
- Conclusion: True positive for simulated suspicious activity in this training dataset; this does not establish a real-world incident or prove credentials were extracted.
- Limitation: The rule searches the full event message, so child events containing the parent command line also match. Do not interpret five matches as five independent launches.