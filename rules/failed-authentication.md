# Detection rule: clustered authentication failure followed by success

**Purpose:** prioritize authentication activity for analyst review.

**Input:** normalized, time-zone-aware events; identity and source IP; isolated scenario ID for the teaching fixture.

**Logic:** group authentication events by scenario, user, source IP. At a success event, count preceding failures for that group in the inclusive lookback interval. Alert if count meets or exceeds threshold. Include contributing IDs and success ID. Clear previous failures for the group after success. Do not include future events, events from a different identity or labels.

Default threshold: 3 failures; window: 300 seconds.

**Known FP:** legitimate forgotten password followed by correct entry. **Known FN:** activity with only one/two failures; different identity/source combinations; missing authentication logs. No live detection coverage claim. No credential collection, brute-force procedure or exploit is involved.

**Tuning:** track workload and recall together; include held-out scenarios; add context only with independent corroboration.
