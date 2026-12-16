# Analysis Methodology

## Data sources
- APT29 Day 1 host telemetry in JSON Lines format.
- NASHUA Zeek DNS logs.

Both are training datasets. Findings describe the supplied telemetry, not a live environment.

## Analysis process
1. Inspect the event structure and identify useful fields, timestamps, and event types.
2. Form a specific hypothesis before each hunt.
3. Write Sigma detections based on observed telemetry and document expected false positives.
4. Validate rule syntax with `sigma check`.
5. Test rules against the dataset with `sigma match`, specifying the event file and log source.
6. Review matched records and correlate related activity using process IDs, process GUIDs, and timestamps.
7. Document the evidence, ATT&CK mapping, limitations, and assessment in hunt or case reports.

## Evidence handling
- Record event numbers and timestamps in UTC where available.
- Treat a rule match as a signal to investigate, not proof of malicious activity.
- Distinguish observed evidence from hypotheses and unknowns.

## Limitations
- The datasets are simulated and may not represent a complete real-world environment.
- No failed-logon evidence was confirmed by the searches performed.
- The reviewed DNS sample did not confirm command-and-control activity.
- IOC reputation was not independently checked.