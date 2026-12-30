# 04 — Incident response, evidence integrity and recovery

**Time:** 3 hours.

Incident response should be integrated with risk management and preparation as well as detection, response and recovery. The lab follows the principles of NIST SP 800-61 Rev. 3 without reproducing its text. Containment is risk-sensitive and should use approved authority: disabling accounts, revoking sessions or isolating an endpoint can disrupt work and should be coordinated. Preserve evidence before destructive actions when feasible.

## Evidence handling exercise

Compute a SHA-256 digest of the original synthetic JSONL file. Record identifier, collector role, UTC time, source description, digest, storage location, transfer history and reason. Copy the file and modify one harmless character; recompute digest; show difference. A hash provides integrity comparison, not authenticity, authorship, time of collection or chain-of-custody proof by itself. Preserve the original and work on a copy.

## Response selection table

| Phase | Proposed action | Verification |
|---|---|---|
| Preparation | Inventory, access rights, escalation criteria | Review maintenance and response roles |
| Detection | Validate relevant events, timestamps, identity | Repeat rule result and corroborate |
| Response | Authorized temporary account/session controls as appropriate | Confirm chosen control and assess service impact |
| Recovery | Restore intended access after verification | Check authentication, expected services and monitoring |
| Improvement | Record coverage gaps, tune detection | Regression tests; approval and change log |

In the fictional incident, decide whether to recommend account protection, endpoint review or monitoring only. Include decision owner, scope, rollback/recovery conditions and user impact. Do not execute response actions on a real system.

**Exit ticket:** what a matching hash proves and what it cannot prove; identify who must authorize containment in a real organization.
