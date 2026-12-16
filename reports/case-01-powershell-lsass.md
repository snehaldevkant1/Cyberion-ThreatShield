# Case 01: PowerShell Access to LSASS

## Summary
The APT29 training dataset shows PowerShell starting with hidden execution settings and later accessing LSASS.

## Timeline (UTC)
- 02:58:44 — PowerShell process 2976 starts. Its command line shows code extracted from an image and executed.
- 03:05:16 — The same process accesses `lsass.exe` twice, with access values `0x1F3FFF` and `0x1FFFFF`.

## Evidence
The PowerShell Process GUID matches between the process-start event and both LSASS-access events.

## Root Cause Analysis
PowerShell process 2976 ran hidden with execution-policy bypass. Its command line extracted code from `C:\Users\pbeesly\Downloads\monkey.png` and executed it. The initial access method and how the image arrived on the host are unknown.

## Evidence References
- Dataset: `apt29_evals_day1_manual_2020-05-01225525.json`
- Process start: 02:58:44 UTC; PID 2976. The process GUID matches the later LSASS events.
- Process GUID: `{47ab858c-e1e4-5eac-b803-000000000400}`; it matches the source process GUID in both LSASS-access records.
- LSASS access: records #53267 and #53270, at 03:05:16 UTC.
- Related rules: PowerShell Accessing LSASS (`b7f09c2e-6ed2-4c8f-a0b1-35a5e3d1c842`); Hidden PowerShell With Execution Policy Bypass (`eaa2a462-1f54-4f4f-9654-7fae2785c0ca`).

## ATT&CK techniques
- T1059.001 — PowerShell
- T1003.001 — LSASS Memory

## Assessment
True positive for simulated malicious activity in this training dataset. This does not establish a real-world incident.

## Impact and unknowns
LSASS access creates potential credential-exposure risk. The evidence reviewed does not establish that credentials were extracted or used. The initial entry point is unknown.

## Closure
**Closure classification:** True positive for simulated malicious activity in the APT29 training dataset. Further investigation would look for related credential use and other affected systems.