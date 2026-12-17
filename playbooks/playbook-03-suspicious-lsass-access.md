# Playbook 03: Suspicious LSASS Access

## Trigger
An alert identifies an unusual process accessing LSASS, the Windows process that handles authentication.

## Objective
Assess potential credential-access activity without assuming that access means credentials were extracted.

## Analyst steps
1. Record the host, time, user, source process, process ID and GUID, target process, and access details.
2. Review the source process's path, command line, parent process, and start time.
3. Correlate events using the process GUID. Look for related suspicious execution and authentication activity.
4. Check for similar activity on other hosts and assess what evidence is available.
5. Preserve relevant logs and escalate according to your incident-response process. Contain the host only with proper authorization.
6. Consider credential resets or other account actions only when supported by the evidence and approved by the response team.

## Decision
- **Confirmed suspicious:** Escalate and document the supporting evidence.
- **Benign/authorized:** Record the explanation and any tuning needed.
- **Inconclusive:** Preserve evidence and identify what further investigation is needed.

## Containment
With incident-lead approval, isolate the affected host using approved endpoint controls and preserve volatile evidence. Restrict a suspected source account only when supporting evidence and the identity team justify it. Do not assume LSASS access means credentials were extracted.

## Eradication and recovery
After evidence is preserved, remove confirmed malicious tooling and persistence, investigate any process injection or credential-access evidence, and rotate potentially exposed credentials only when the response team determines exposure is plausible. Rebuild from a trusted image if host integrity cannot be established; validate endpoint protections before reconnecting it.

## Stakeholder communications
Notify the incident lead, endpoint and identity teams, and affected system owner through approved channels. Report the process/host evidence, whether credential access or extraction was confirmed, containment actions, and remaining uncertainty. Use approved channels for any credential-exposure notification.

## Dataset note
The APT29 dataset is simulated training telemetry. LSASS access is a concern to investigate, but by itself does not prove credentials were extracted.