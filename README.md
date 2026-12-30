# Advanced Cybersecurity Operations — Detection, Analysis and Incident Response

**Dr. Gönül Altay | Cisco Networking Academy Instructor | Computer Engineer and Researcher**

An independent, defensive cybersecurity learning repository that connects network telemetry, security operations, incident analysis, evaluation metrics and evidence-based response. The emphasis is on how an analyst distinguishes an alert from a demonstrable incident, and how detection quality changes when thresholds, context and data limitations change.

## Instructor background

- Introduction to Cybersecurity (Cisco, 2019).
- Cybersecurity Train-the-Trainer (Palo Alto Networks, 2020; course 3.02.03.02.038).
- Advanced Cybersecurity Train-the-Trainer (Cisco CyberOps Associate, 2020; course 3.02.03.02.043).
- CCNA-3 (Enterprise Networking, Security & Automation) Train-the-Trainer (2021).
- Computer engineering research in machine learning and quantum autoencoders for network anomaly detection.

The documented courses and instructor role are not a claim of an active CyberOps Associate certification obtained by exam. The exercises below use original synthetic data, not research manuscript code, institutional logs or official vendor courseware.

## Learning pathway

| Module | Hours | Practical outcome |
|---|---:|---|
| [01 Network defense and telemetry](modules/01-telemetry.md) | 3 | Select evidence sources and normalize timestamps |
| [02 Detection engineering](modules/02-detection.md) | 3 | Implement and evaluate contextual detection rules |
| [03 SOC triage and investigation](modules/03-triage.md) | 3 | Correlate logs and distinguish evidence from hypothesis |
| [04 Incident response and integrity](modules/04-response.md) | 3 | Develop containment and recovery plan; hash evidence |
| [05 Security analytics evaluation](modules/05-evaluation.md) | 3 | Calculate confusion matrices and threshold comparisons |
| [06 Incident capstone](modules/06-capstone.md) | 2 | Present incident report with uncertainty and actions |

## Practical resources

- [Synthetic event dataset](fixtures/events.jsonl) and [dataset card](fixtures/dataset-card.md)
- [Scenario labels](fixtures/labels.json) used only for evaluation
- [Offline detection and evaluation](src/detection.py)
- [Detection rule specification](rules/failed-authentication.md)
- [Incident report template](instructor/incident-report-template.md)
- [Assessment and material review](instructor/)
- [Execution and test evidence](evidence/)

## Reproduce

Python 3.10+; no third-party package, credentials, live network connection or packet capture required.

    python -m src.detection
    python -m unittest discover -s tests -v

All examples are defensive, offline and synthetic. No live penetration testing, exploit execution, password guessing or external device access is part of the repository. The small dataset is designed to expose false positive and false negative behavior, not to benchmark production detection systems.

## References

- [Cisco Networking Academy](https://www.netacad.com/)
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
- [MITRE ATT&CK — Enterprise](https://attack.mitre.org/matrices/enterprise/)
- [Zeek documentation](https://docs.zeek.org/)
- [Suricata documentation](https://docs.suricata.io/)

Original learning content; external standards and tool documentation are linked, not copied.
