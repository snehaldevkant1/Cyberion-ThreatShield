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

## Dataset note
The APT29 dataset is simulated training telemetry. LSASS access is a concern to investigate, but by itself does not prove credentials were extracted.