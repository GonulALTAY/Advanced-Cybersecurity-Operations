# Assessment and answer guidance

| Criterion | Points | Full evidence |
|---|---:|---|
| Telemetry literacy | 15 | Correct source interpretation, timestamps, limitations |
| Detection engineering | 20 | Rule logic, context, regression tests |
| Analyst triage | 20 | Evidence IDs, timelines, alternative explanations |
| Incident response | 20 | Risk-sensitive proposal, authorization, recovery |
| Evaluation | 15 | Confusion matrix, threshold trade-offs, limitations |
| Reproducibility and integrity | 10 | Execution records, digest, accurate documentation |

Diagnostic questions: Does a firewall allow log prove successful communication? Does a failed login prove malicious intent? Does a matching hash prove authorship? All three: no; explain why.

Worked guidance: default alerts A/B/E; C missed; D/F benign without alert. B illustrates a false positive and why analyst verification matters. A's extra context supports an investigation, not proof of exfiltration. For threshold 5 only E alerts; lower workload, reduced recall. For threshold 2 A/B/C/E alert; recall improves but B remains a false positive. Real detection needs held-out data and representative telemetry.

Use scenario variants rather than repeating exact labels for final assessment. Grade full, partial or no evidence per criterion. No learner or device performance claims without authentic observation.
