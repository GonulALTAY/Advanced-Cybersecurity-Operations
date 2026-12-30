# 05 — Detection evaluation and experimental rigor

**Time:** 3 hours.

Assess detection against labelled scenarios. Scenario-level unit is one isolated case, not individual event records; counting alerts as events can inflate metrics. True positive = labelled incident case alerted; false positive = benign case alerted; false negative = incident missed; true negative = benign and not alerted.

Precision = TP / (TP + FP); recall = TP / (TP + FN); false-positive rate = FP / (FP + TN); F1 = 2 × precision × recall / (precision + recall). Undefined denominators are represented by null in the implementation. Accuracy alone can appear high when incidents are rare.

## Experiment protocol

Keep fixture and labels fixed. Vary only failure threshold at a five-minute window. Run the experiment and examine the actual results JSON printed. At threshold 3 expected TP=2, FP=1, FN=1, TN=2. Explain how changing threshold alters results. Verify counts manually.

| Risk | Methodological response |
|---|---|
| Label leakage | Separate labels from detection; use only for evaluation |
| Temporal leakage | Split future experiments by time/session, not random duplicate events |
| Class imbalance | Report precision, recall, FPR and alert workload |
| Artificial benchmark | Describe synthetic origin, sample size and scenario construction |
| Threshold overfitting | Tune on validation set; use held-out test data for final result |
| False certainty | Report unknown labels and unresolved hypotheses rather than forced classifications |

A real anomaly-detection research experiment may compare statistical, classical ML or quantum-inspired approaches, but must control feature preprocessing, dataset partitions, random seeds and compute budget. Do not infer efficacy for these methods from the rule toy dataset. This motivates further experiments rather than claiming novelty, performance or hardware results.

**Deliverable:** confusion matrix and threshold reasoning; explain why six scenarios do not justify statistical significance or real-world generalization.
