import unittest, json, tempfile
from pathlib import Path
from copy import deepcopy
from src.detection import *
ROOT=Path(__file__).resolve().parents[1]
EVENTS=[json.loads(x) for x in (ROOT/"fixtures/events.jsonl").read_text().splitlines()]
LABELS=json.loads((ROOT/"fixtures/labels.json").read_text())
class DetectionTests(unittest.TestCase):
    def test_default(self): self.assertEqual({a["scenario"] for a in detect(EVENTS)},{"A","B","E"})
    def test_metrics(self):
        r=evaluate(detect(EVENTS),LABELS)
        self.assertEqual((r["tp"],r["fp"],r["fn"],r["tn"]),(2,1,1,2))
        self.assertAlmostEqual(r["precision"],2/3)
        self.assertAlmostEqual(r["recall"],2/3)
    def test_threshold(self):
        self.assertEqual({a["scenario"] for a in detect(EVENTS,2)},{"A","B","C","E"})
        self.assertEqual({a["scenario"] for a in detect(EVENTS,5)},{"E"})
    def test_order(self): self.assertEqual(detect(EVENTS),detect(EVENTS[::-1]))
    def test_window(self): self.assertNotIn("F",{a["scenario"] for a in detect(EVENTS)})
    def test_short_window(self): self.assertNotIn("A",{a["scenario"] for a in detect(EVENTS,3,30)})
    def test_separate_users(self):
        data=[deepcopy(e) for e in EVENTS if e["scenario"]=="B"]
        data[0]["user"]="other"
        self.assertEqual(detect(data),[])
    def test_source_separation(self):
        data=[deepcopy(e) for e in EVENTS if e["scenario"]=="B"]
        data[0]["source_ip"]="198.51.100.9"
        self.assertEqual(detect(data),[])
    def test_duplicate(self):
        with self.assertRaises(ValueError): detect(EVENTS+[EVENTS[0]])
    def test_naive_timestamp(self):
        bad=deepcopy(EVENTS); bad[0]["timestamp"]="2026-01-01T10:00:00"
        with self.assertRaises(ValueError): detect(bad)
    def test_bad_ip(self):
        bad=deepcopy(EVENTS); bad[0]["source_ip"]="not-an-ip"
        with self.assertRaises(ValueError): detect(bad)
    def test_no_double_count(self):
        data=[deepcopy(e) for e in EVENTS if e["scenario"]=="B"]
        extra=deepcopy(data[-1]); extra["event_id"]="B-extra"; extra["timestamp"]="2026-01-01T11:01:00+00:00"
        self.assertEqual(len(detect(data+[extra])),1)
    def test_empty_metrics(self):
        self.assertIsNone(evaluate([],{"benign":False})["precision"])
    def test_invalid_threshold(self):
        with self.assertRaises(ValueError): detect(EVENTS,0)
    def test_digest(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"sample"; f.write_text("original"); orig=file_digest(f)
            f.write_text("changed"); self.assertNotEqual(orig,file_digest(f))
    def test_unknown_label(self):
        with self.assertRaises(ValueError): evaluate([{"scenario":"unknown"}],LABELS)
if __name__=="__main__": unittest.main()
