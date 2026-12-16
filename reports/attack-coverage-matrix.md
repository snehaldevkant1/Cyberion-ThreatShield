# MITRE ATT&CK Coverage Matrix

**Status guide:** Covered = supported by a tested detection and direct evidence; Partially Covered = behavior was investigated or has limited evidence but lacks a fully specific tested rule; Not Covered = reviewed but no supporting finding or supported detection was confirmed.

| Technique ID | Technique | Tactic | Data source | Status | Supporting evidence |
|---|---|---|---|---|---|
| T1059.001 | PowerShell | Execution | Windows process-creation events | Covered | Hidden PowerShell rule; record #6930; Hunt 02 |
| T1204.002 | Malicious File | Execution | Windows process-creation events | Covered | SCR detection rule tested; record #373, PID 8524; simulated data; maliciousness not independently confirmed |
| T1078 | Valid Accounts | Initial Access / Persistence / Privilege Escalation | Windows Security logs | Covered | Tuned Event ID 4672 rule tested; 153 matches after excluding `SYSTEM`; remaining matches still require contextual review |
| T1003.001 | LSASS Memory | Credential Access | Windows process-access events | Covered | LSASS access rule; records #53267 and #53270; Case 01 |
| T1055 | Process Injection | Defense Evasion | Windows create-remote-thread events | Covered | PowerShell-to-LSASS remote-thread rule tested; record #53268; simulated activity; successful injection not independently confirmed |
| T1543.003 | Windows Service | Persistence / Privilege Escalation | Windows System event logs | Covered | PsExec service installation rule tested; four Event ID 7045 matches; authorized administration is a possible explanation |
| T1021.002 | SMB/Windows Admin Shares | Lateral Movement | Windows Security Event ID 5145 | Covered | Tested rule detects four write-data requests for `PSEXESVC.exe` on `ADMIN$`; source `10.0.1.4`; authorized PsExec administration remains possible |
| T1021.001 | Remote Desktop Protocol | Lateral Movement | Windows Security Event ID 4624 | Partially Covered | Two Event ID 4624 Type 10 logons for `pbeesly` from `172.18.39.2` at records #91627 and #91629; the logon IDs are different and one has a matching Event ID 4672 record |
| T1059.003 | Windows Command Shell | Execution | Windows process-creation events | Covered | Repeated `cmd.exe` process creation and shell execution in the SCRANTON/PBEESLY process chain; evidence is limited to simulated telemetry |
| T1016 | System Network Configuration Discovery | Discovery | Windows process-creation events | Partially Covered | `ipconfig.exe /all`, `route.exe print`, and `arp.exe /a` executed on SCRANTON during the later investigation timeline |
| T1070.004 | File Deletion | Defense Evasion | Windows process-creation events | Covered | `sdelete64.exe` removed `C:\ProgramData\victim\...cod.3aka3.scr` from SCRANTON; 12 process-creation and Security events reviewed |
| T1560.001 | Archive via Utility | Collection | Windows process-creation events | Covered | `Rar.exe` created `working.zip` from `C:\Users\pbeesly\AppData\Roaming\working.zip` on NASHUA |
| T1053.005 | Scheduled Task | Persistence / Privilege Escalation / Execution | Windows Security Event ID 4702 | Partially Covered | 14 scheduled-task update events were reviewed; most were Windows/Group Policy maintenance tasks, so individual benign/malicious intent was not established |
| T1005 | Data from Local System | Collection | Windows process/file and process-creation events | Partially Covered | PowerShell read `monkey.png` and the PBEESLY session later created `working.zip`; the evidence establishes collection activity but not confirmed exfiltration |
| T1135 | Network Share Discovery | Discovery | Windows Security Event ID 5145 | Partially Covered | Repeated access to `IPC$`, `SYSVOL`, and `ADMIN$` share objects; the events include SAMR and administrative-share access on internal hosts |
| T1570 | Lateral Tool Transfer | Lateral Movement | Windows Security Event ID 5145 and process-creation events | Covered | PsExec/PSEXESVC and `python.exe` activity included access and write activity on `ADMIN$`; correlated with PSEXESVC service installation |
| T1105 | Ingress Tool Transfer | Command and Control / Lateral Movement | Windows Security and process-creation events | Covered | PSEXESVC and Python tooling appeared in `ADMIN$` share activity and remote execution; confirmed as an observation, not proof of successful tool transfer |
| T1218.011 | Rundll32 | Defense Evasion | Windows process-creation events | Covered | Tested rule matched five launches of `rundll32.exe` invoking `davclnt.dll,DavSetCookie` with an HTTP WebDAV URL; authorized WebDAV use remains a possible explanation |
| T1027.003 | Steganography | Defense Evasion | Windows process-creation logs | Partially Covered | Hunt 02, record #6930: PowerShell reads pixel data from `monkey.png` and executes recovered code |
| T1071.004 | DNS | Command and Control | Zeek DNS logs | Not Covered | 21 records reviewed; 6 NXDOMAIN responses; no C2 activity confirmed |

> Evidence is from simulated training telemetry, not a real-world incident.