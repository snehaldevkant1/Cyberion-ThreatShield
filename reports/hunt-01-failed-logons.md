# Hunt 01: Possible Password Guessing

- Hypothesis: Repeated failed logons may indicate password guessing.
- ATT&CK: T1110.001 — Password Guessing
- Dataset: APT29 Day 1 host JSON file.
- Method: Searched the full file for failed-logon wording, then reviewed broad keyword matches.
- Findings: Exact search found 0 failed-logon events. The first 5 broad matches were “Image loaded” events, not logons.
- Conclusion: Inconclusive. No supporting evidence was found by these searches; other event formats or logs may be needed.