# Case 02: Suspicious Executable and File Staging

## Summary
The APT29 training logs show an executable launched from a victim directory, making a network connection, and creating `monkey.png`. That image file is referenced in the PowerShell activity documented in Case 01. These findings may belong to the same simulated activity.

## Timeline (UTC)
- 02:55:56 — Process PID 8524 starts under `DMEVALS\pbeesly`, with `explorer.exe` as its parent.
- 02:55:59 — The process initiates TCP from `10.0.1.4` to `192.168.0.5:1234`. The purpose of this connection is unknown.
- 02:56:00 — The process makes DNS queries, including `SCRANTON`.
- 02:57:00 — The process creates `C:\Users\pbeesly\Downloads\monkey.png`.

## Evidence references
- Dataset: `apt29_evals_day1_manual_2020-05-01225525.json`
- Process start: record #373; PID 8524; parent image `C:\Windows\explorer.exe`.
- SHA256: `0DF38A55D940F498478EB03683C94D4584236E100125B526A67650BA54DF4AE4`
- Network connection: record #567; TCP to `192.168.0.5:1234`.
- DNS queries: records #583 and #591.
- File creation: record #3610; `monkey.png`.
- Related investigation: Case 01 describes PowerShell executing code extracted from `monkey.png`.

## Assessment
Suspicious activity in simulated training telemetry. The events support a link between this executable and the later use of `monkey.png`; they do not establish what the network connection was used for or prove a real-world incident.

## Closure
**Classification:** Suspicious simulated activity; related to Case 01. Further investigation would identify the network endpoint and examine the created file.