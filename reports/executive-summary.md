# Executive Summary

## Objective

Cyberion ThreatShield is a detection engineering and threat hunting project using public APT29 training telemetry and Zeek DNS logs. The work focuses on tested Sigma detections, threat hunts, incident-style case reports, process correlation, and response guidance.

## Work completed

- Reviewed Windows process, process-access, network, DNS, authentication, and Zeek DNS telemetry.
- Created, validated, and tested eleven standalone Sigma detections.
- Created and tested four correlation-style Sigma rules.
- Completed two evidence-backed false-positive tuning passes using dataset evidence and re-tested both changes. A third rule-specificity review was documented but did not qualify as a false-positive tuning pass because the candidate event was not demonstrably benign.
- Completed two threat hunts.
- Completed two incident-style case reports.
- Created three incident-response playbooks.
- Documented indicators, methodology, and MITRE ATT&CK coverage.

## Key findings

- Hidden PowerShell with execution-policy bypass was observed in the APT29 dataset.
- The same PowerShell process later accessed LSASS. The access was suspicious, but the evidence did not prove credential extraction.
- A suspicious SCR process launched from `C:\ProgramData\victim`, made a TCP connection to `192.168.0.5:1234`, queried `SCRANTON`, and created `monkey.png`.
- Four Windows System events recorded installation of the `PSEXESVC` service; authorized PsExec administration remains a possible explanation.
- Four Security Event ID 5145 events recorded write-data access requests for `PSEXESVC.exe` on the `ADMIN$` share from `10.0.1.4`, preceding the service-install events. Authorized PsExec administration remains a possible explanation; Event ID 5145 does not confirm the writes succeeded.
- A temporal correlation links those four `ADMIN$` write-access requests to subsequent PSEXESVC service-install events on NASHUA, 18–21 seconds later. Authorized PsExec activity remains a possible explanation.
- The ATT&CK matrix assesses 20 techniques: 6 Covered, 13 Partially Covered, and 1 Not Covered. Partial and uncovered items are retained as gaps rather than counted as validated detections.
- Two Windows Security Event ID 4624 Type 10 logons for `pbeesly` originated from `172.18.39.2` on SCRANTON at 23:20:46. One logon ID had an associated Event ID 4672 privilege assignment. The logon IDs differed, so later process activity was kept linked to its exact session context.
- Two PowerShell Event ID 4104 script blocks combined Base64 decoding and GZip decompression; these are investigation leads, not proof of compromise.
- Five process-creation events show `rundll32.exe` invoking `davclnt.dll,DavSetCookie` with an HTTP WebDAV URL to `192.168.0.4`. No matching process network-connection event was confirmed; authorized WebDAV use remains possible.
- PowerShell activity referenced code associated with `monkey.png`; the matrix treats the related steganography technique as partially covered because the available evidence does not establish the full extraction mechanism.
- The Zeek DNS sample contained normal internal and Microsoft/Bing-style lookups plus NXDOMAIN responses. No confirmed DNS command-and-control behavior was found.
- The exact failed-logon hunt found no matching events and is recorded as inconclusive.

## Limitations

The telemetry is simulated training data, not evidence of a real-world incident. Individual detections are signals for investigation; rule matches do not independently prove malicious intent or a completed attack.

## Remaining PRD gap

- A third false-positive tuning pass remains outstanding. Do not claim completion until a genuinely benign event is identified, the rule logic is changed for a defensible reason, and before/after results plus the trade-off are recorded.
- Exact SHA-256 and endpoint reputation was not verified. IOC notes cite public dataset/actor context without claiming an exact match.
- Fifteen rules (11 standalone and 4 correlations) have ATT&CK tags and require a final validation/test run after documentation changes.
- Refresh the final presentation and DOCX report from the revised matrix and case assessment, then verify the published copies match the workspace.
