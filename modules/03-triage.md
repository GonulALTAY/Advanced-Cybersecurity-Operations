# 03 — SOC triage, correlation and investigation

**Time:** 3 hours.

Triage estimates urgency and evidence quality. Validate whether events refer to the same account, host, session or time interval. A shared IP may represent many clients behind NAT or a proxy. Time-zone conversion and clock offset are essential for ordering. A high-severity alert can be a false positive; a low-confidence observation can be relevant in a broader incident.

## Analyst workflow

1. Identify affected identities/assets and time bounds; preserve original logs.
2. Validate rule conditions and event IDs. Compare failed and successful events, then nearby endpoint/DNS/network context.
3. Document alternative explanations. Is user behavior consistent with expected access? Was maintenance authorized? Are sensors complete?
4. Distinguish confidence from impact. Impact involves privilege, asset sensitivity and observed activity; confidence reflects evidence strength.
5. Escalate with an explicit evidence gap; request authorized identity or endpoint validation.

### Scenario A vs B

Both match at threshold three. Scenario A contains a later outbound flow to a documentation network and unusual endpoint context. The sequence justifies investigation; it does not prove data was stolen. Scenario B contains contextual help-desk confirmation in scenario notes; classify as a benign training case only because simulated analyst verification established this. In production the analyst may need independent verification of such confirmation.

| Field | Evidence-based statement |
|---|---|
| Observed | Failure count, success event, account, UTC time and event IDs |
| Inferred | Activity pattern is consistent with but not proof of unauthorized use |
| Missing | Session/device attribution, user confirmation, endpoint detail |
| Decision | Severity and next authorized investigation action |

MITRE ATT&CK may help classify suspected credential-access patterns, including T1110 (Brute Force) as a hypothesis; repeated failed logins alone do not establish that technique occurred. Map only after evidence supports the association.

**Deliverable:** compare two alerts using the report template, state confidence and alternative hypothesis, and provide an escalation rationale.
