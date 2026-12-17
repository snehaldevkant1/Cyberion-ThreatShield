# Playbook 02: Repeated Failed Logons

## Trigger
An alert or investigation identifies repeated failed logons or an unusual authentication pattern.

## Objective
Determine whether the activity may indicate password guessing, a user mistake, or another cause.

## Analyst steps
1. Record the time range, account, source host or address, and the event source.
2. Review structured event fields and confirm each candidate is actually a failed logon. Do not treat a raw-text search for `4625` alone as proof; unrelated fields can contain the same digits.
3. Group failures by account and source over the relevant time range. Check whether a successful logon followed them.
4. Look for context, such as a known user device, a service account, or an expected administrative task.
5. Check available authentication and endpoint logs for related activity.
6. Escalate suspicious patterns. Take actions such as disabling an account or blocking a source only with authorization and supporting evidence.

## Decision
- **Confirmed suspicious:** Escalate and document the evidence.
- **Benign/authorized:** Record the explanation and any tuning needed.
- **Inconclusive:** Document what was checked and what evidence is still needed.

## Containment
With incident-lead and identity-team approval, revoke active sessions or temporarily restrict the account when the evidence supports account compromise. Block a source only after validating ownership and business impact. Preserve authentication and endpoint logs before making changes.

## Eradication and recovery
If compromise is confirmed, reset credentials using the identity team's process, review MFA and recovery factors, remove unauthorized access or persistence, and validate account activity after recovery. Restore normal access only after the account owner and incident lead approve.

## Stakeholder communications
Notify the incident lead, identity team, and affected account owner through approved channels. Communicate the time range, confirmed success/failure events, actions taken, user guidance, and unresolved questions while avoiding disclosure of sensitive authentication details.

## Dataset note
Hunt 01 found no exact failed-logon phrase, and its broad keyword results included unrelated events. That result is inconclusive; it does not confirm password guessing.