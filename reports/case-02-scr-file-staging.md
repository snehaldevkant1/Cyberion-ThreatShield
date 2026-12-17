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
The sequence is suspicious within simulated training telemetry and is consistent with the exercise's adversary activity. The process, network connection, DNS queries, and file creation are observed facts; the exact purpose of the connection and the file's contents are not established by this case evidence.

## Closure
**Classification:** True positive for the suspicious-activity detection in the training scenario; this is not a finding of a real-world compromise.

**Root cause:** The most supportable explanation is execution of the observed SCR program from the `ProgramData\victim` directory, followed by network/DNS activity and creation of `monkey.png`. Case 01 links the file to later PowerShell activity, but the available evidence does not establish how the program arrived on the host or the precise purpose of its network traffic.

**Impact:** Confirmed activity is limited to process execution, a TCP connection attempt to the private address `192.168.0.5:1234`, DNS queries, and file creation. The logs do not establish successful command-and-control, data exfiltration, credential extraction, or persistence. Real-world impact is not applicable to this synthetic dataset.

**Disposition:** Closed as a true-positive training detection with unresolved attribution and impact details. In a real incident, preserve and analyze the executable and created file, identify the endpoint owner, and review host/network telemetry before containment or recovery actions.