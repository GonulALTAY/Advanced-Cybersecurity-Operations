# 01 — Network defense and security telemetry

**Time:** 3 hours. **Prerequisites:** TCP/IP, routing, basic operating systems.

In a SOC, multiple data sources answer different questions. A firewall log describes a policy decision, not necessarily an end-to-end session; a flow record summarizes communication, not payload; DNS records show names/queries but do not automatically establish intent; an authentication record represents identity activity; endpoint telemetry may show process or file context. Inspect data provenance and sensor coverage before interpreting absence of an event.

| Source | Useful fields | Limitations |
|---|---|---|
| Authentication | timestamp, account, source, outcome | Shared systems, typos, clock skew |
| Flow/firewall | source/destination, ports, decision, bytes | NAT, encryption, missing directions |
| DNS | query, result, resolver, timestamp | Caching, encrypted DNS, benign automated behavior |
| Endpoint/EDR | host, event type, process context | Partial deployment, sensor state |
| Asset inventory | owner, criticality, expected use | Stale records, incomplete ownership |

## Practical

Read the JSONL dataset. Normalize timezone-aware timestamps to UTC; identify event_id, source, account, source IP and event type fields. Sort events deterministically. Identify perspectives: the IP is a log attribute, not a proof of person or machine identity. The ranges 192.0.2.0/24 and 198.51.100.0/24 are documentation addresses; domains end in .example.

Document why a failed authentication alone is not an incident. Multiple failures may indicate user error, stale credentials, or malicious activity. Defenders need contextual verification. Use the fixture only; no actual logs are collected.

## Exercise

Reconstruct a timeline for one scenario. Remove the success event from a copy; explain what becomes uncertain rather than claiming the incident disappeared. Change event order; demonstrate that normalization restores order. Reject duplicate event IDs and timestamps lacking a UTC offset.

**Deliverable:** data dictionary, timeline and at least two coverage limitations.
