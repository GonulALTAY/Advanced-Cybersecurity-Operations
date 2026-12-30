# 02 — Detection engineering and rule validation

**Time:** 3 hours.

An alert is evidence meeting a rule, not a conclusion. The lab defines a transparent authentication pattern: repeated failure events for the same account and source IP, followed by a success within a bounded time interval. The threshold and window affect sensitivity. Legitimate activity can match this pattern, and some malicious cases do not. The rule is a detection heuristic, not an attack classifier.

Read the [rule](../rules/failed-authentication.md). Inspect the sliding-window logic: sort, maintain failures by scenario/account/source, remove old failures, compare count on success. Clear that key's failures following a success to avoid reusing the same event burst. Alert includes event IDs, account, source and time for analyst verification.

## Controlled cases

| Case | Context | Expected at threshold 3 |
|---|---|---|
| A | Repeated failures followed by success, additional network context | Alert |
| B | Legitimate repeated failures then successful login | Alert (false positive) |
| C | Suspicious case with fewer failures | No alert (false negative) |
| D | Routine successful login | No alert |
| E | Suspicious repeated failures and success | Alert |
| F | Repeated failures outside time window | No alert |

The labels are human-constructed scenario truth for the exercise; detection does not use them. Scenario boundaries serve as isolated experimental sessions, not a field available in production.

## Lab work

Run threshold values 2, 3, 5 in the included experiment. Explain why decreasing a threshold can increase alert volume. Change the time window to 60 seconds and discuss the difference. Add a regression case for records from two distinct users so their failures cannot be merged into one alert.

Context such as asset criticality, successful MFA, authorized maintenance and endpoint evidence can help triage; do not suppress all alerts solely because a source is familiar. Treat indicators as hypotheses with explicit follow-up actions.

**Assessment:** explain the rule's decision for all six cases and propose one defensible improvement with a new positive and negative test.

**Timestamp ties:** the implementation uses event ID as a deterministic tie-breaker for reproducibility, not evidence of real chronological order. In production use source sequence information and clock-quality metadata where available; classify ambiguous ordering as uncertain.
