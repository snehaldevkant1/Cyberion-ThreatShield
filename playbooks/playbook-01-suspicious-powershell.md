# Playbook 01: Suspicious PowerShell Activity

## Trigger
The [Hidden PowerShell With Execution Policy Bypass rule](</D:/Project 2/Cyberion ThreatShield/rules/win_hidden_powershell_bypass.yml>) alerts.

## Objective
Verify whether the PowerShell activity is suspicious, understand its scope, and document the response.

## Analyst steps
1. Record the alert time, host, user, process ID, process GUID, and full command line.
2. Review the process's parent and child events. Check whether hidden execution or execution-policy bypass appears in the process's own command line.
3. Look for related activity, such as code being loaded from an unusual file or access to LSASS.
4. Check for similar activity on other hosts or under the same user account.
5. Preserve relevant logs and evidence. Follow your organization's incident-response process.
6. If this is a real environment, escalate and contain the host only with proper authorization. Do not delete files or terminate processes before following evidence-preservation procedures.

## Decision
- **Confirmed suspicious:** Escalate for incident response and document supporting evidence.
- **Benign/authorized:** Record the reason and any tuning needed.
- **Inconclusive:** Preserve evidence and request further investigation.

## Containment
With incident-lead approval, isolate the affected host using the organization's endpoint controls while preserving forensic access. Disable or restrict an account only when evidence links it to the activity and the identity team approves. Avoid terminating processes before volatile evidence is captured.

## Eradication and recovery
After evidence collection, remove confirmed malicious artifacts through the approved response process, remediate the execution path or persistence mechanism if found, rotate credentials only when exposure is supported, and restore the host from a trusted source if integrity is uncertain. Validate monitoring and normal business operation before returning it to service.

## Stakeholder communications
Notify the incident lead and endpoint, identity, and business owners through approved channels. Share confirmed facts, affected assets/accounts, actions taken, remaining uncertainties, and the next update time; do not describe dataset observations as a real incident.

## Documentation
Record the evidence reviewed, decision, actions taken, approver, and unresolved questions.

## Dataset note
The project’s APT29 data is simulated training telemetry. Findings from it are not evidence of a real-world incident.