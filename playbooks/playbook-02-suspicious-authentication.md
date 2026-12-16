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

## Dataset note
Hunt 01 found no exact failed-logon phrase, and its broad keyword results included unrelated events. That result is inconclusive; it does not confirm password guessing.