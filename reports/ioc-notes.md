# IOC Notes: APT29 Training Dataset

These are observables from simulated telemetry, not confirmed indicators of a real-world threat.

| Observable | Type | Evidence | Assessment |
|---|---|---|---|
| `0DF38A55D940F498478EB03683C94D4584236E100125B526A67650BA54DF4AE4` | SHA-256 hash | Case 02, record #373; PID 8524 | Hash from the simulated SCR process; reputation not independently checked |
| `192.168.0.5:1234/TCP` | Network endpoint | Case 02, record #567 | Destination observed in the sample; purpose unknown; do not treat as confirmed C2 |
| `C:\Users\pbeesly\Downloads\monkey.png` | File path | Case 02, record #3610; also referenced in Case 01 | File created in the simulated environment and later referenced by PowerShell |

## Limitations
- The source is training telemetry, not a live system.
- No external reputation or threat-intelligence checks were performed.
- These observations alone do not prove maliciousness or justify blocking an address.