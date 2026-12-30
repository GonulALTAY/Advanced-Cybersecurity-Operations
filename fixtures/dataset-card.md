# Synthetic dataset card

Six fictional isolated authentication scenarios. Each contains timestamped auth failures and/or successes; scenario A contains two extra contextual records. Every timestamp is timezone-aware; event IDs are unique. Usernames, IPs and observations are invented. There are three labelled incident cases and three benign cases. Labels are supplied separately and used only for evaluation; they are assigned by scenario design, not independently established real incident ground truth.

| ID | Label | Scenario context (instructor only) |
|---|---|---|
| A | Incident | Unauthorized authentication simulated; additional network/endpoint observations |
| B | Benign | Forgotten password; help-desk verification simulated |
| C | Incident | Low failure count; simulated unauthorized session |
| D | Benign | Routine login |
| E | Incident | Repeated failures followed by simulated unauthorized login |
| F | Benign | Failures outside default time window |

Fields: event_id (unique string), scenario (isolated teaching session), timestamp (ISO-8601), event_type, user, source_ip, optional context. No actual person, credential, device or sensitive institution information. Scenario labels should be hidden during initial triage. This dataset is intentionally too small for production claims.
