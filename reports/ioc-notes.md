# IOC Research and Correlation: APT29 Training Dataset

These are observables from simulated telemetry, not confirmed indicators of a real-world threat.

| Observable | Type | Evidence | Assessment |
|---|---|---|---|
| `0DF38A55D940F498478EB03683C94D4584236E100125B526A67650BA54DF4AE4` | SHA-256 hash | Case 02, record #373; PID 8524 | Hash from the simulated SCR process; reputation not independently checked |
| `192.168.0.5:1234/TCP` | Network endpoint | Case 02, record #567 | Destination observed in the sample; purpose unknown; do not treat as confirmed C2 |
| `C:\Users\pbeesly\Downloads\monkey.png` | File path | Case 02, record #3610; also referenced in Case 01 | File created in the simulated environment and later referenced by PowerShell |

## Public context and validation
- The source is the [OTRF Security-Datasets repository](https://github.com/OTRF/Security-Datasets), which provides the training-data context for this exercise.
- [MITRE ATT&CK's APT29 group profile](https://attack.mitre.org/groups/G0016/) is used only for general actor/technique context. It does not confirm that any exact observable in this dataset is an APT29 IOC.
- No matching public report or reputation result for the exact SHA-256 or `192.168.0.5:1234` was verified for this project. The RFC1918 destination is a private address and must not be treated as a public C2 IOC.

## Operationalization
- Retain the SHA-256 as a sample-specific pivot for local file inventory and sandbox review; do not block or label it globally based only on this dataset.
- Use the private endpoint as a scoped pivot in the training dataset and related lab telemetry, not as a production block indicator.
- Use the file path to correlate process, file, and PowerShell events on the lab host. Validate the file itself before assigning maliciousness.
- The SCR process, TCP, and DNS Sigma detections are behavior/context rules based on the observed process path, not reputation-based IOC rules.

## Limitations
- The source is simulated training telemetry, not a live system.
- Exact IOC reputation was not validated; public sources above provide dataset and actor context only.
- These observations alone do not prove maliciousness, successful command-and-control, or justify blocking an address.