from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from hashlib import sha256
from ipaddress import ip_address
import json

def normalize(events):
    normalized=[]; seen=set()
    for source in events:
        event=dict(source)
        required=("event_id","scenario","timestamp","event_type","user","source_ip")
        if any(k not in event or not isinstance(event[k],str) or not event[k] for k in required):
            raise ValueError("Missing or invalid event fields")
        if event["event_id"] in seen: raise ValueError("Duplicate event ID")
        seen.add(event["event_id"])
        ts=datetime.fromisoformat(event["timestamp"].replace("Z","+00:00"))
        if ts.tzinfo is None or ts.utcoffset() is None: raise ValueError("Timestamp offset required")
        event["time"]=ts.astimezone(timezone.utc)
        event["source_ip"]=str(ip_address(event["source_ip"]))
        normalized.append(event)
    return sorted(normalized,key=lambda e:(e["time"],e["event_id"]))

def detect(events, threshold=3, window_seconds=300):
    if type(threshold) is not int or threshold < 1 or window_seconds <= 0:
        raise ValueError("Positive threshold and window required")
    groups=defaultdict(deque); alerts=[]
    for e in normalize(events):
        if e["event_type"] not in {"auth_failure","auth_success"}: continue
        key=(e["scenario"],e["user"],e["source_ip"])
        failures=groups[key]
        cutoff=e["time"]-timedelta(seconds=window_seconds)
        while failures and failures[0]["time"]<cutoff: failures.popleft()
        if e["event_type"]=="auth_failure": failures.append(e)
        else:
            if len(failures)>=threshold:
                alerts.append({"scenario":e["scenario"],"user":e["user"],"source_ip":e["source_ip"],
                     "success_id":e["event_id"],"timestamp":e["time"].isoformat(),
                     "failure_ids":[f["event_id"] for f in failures],"failure_count":len(failures)})
            failures.clear()
    return alerts

def evaluate(alerts, labels):
    predicted={a["scenario"] for a in alerts}
    if predicted-set(labels): raise ValueError("Unlabelled scenario in evaluation")
    if any(type(v) is not bool for v in labels.values()): raise ValueError("Labels must be boolean")
    tp=sum(truth and key in predicted for key,truth in labels.items())
    fp=sum(not truth and key in predicted for key,truth in labels.items())
    fn=sum(truth and key not in predicted for key,truth in labels.items())
    tn=sum(not truth and key not in predicted for key,truth in labels.items())
    ratio=lambda n,d:n/d if d else None
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=ratio(tp,tp+fp),recall=ratio(tp,tp+fn),
                fpr=ratio(fp,fp+tn),f1=ratio(2*tp,2*tp+fp+fn),accuracy=ratio(tp+tn,len(labels)))

def file_digest(path):
    h=sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()

def main():
    root=Path(__file__).resolve().parents[1]
    path=root/"fixtures/events.jsonl"
    events=[json.loads(line) for line in path.read_text().splitlines()]
    labels=json.loads((root/"fixtures/labels.json").read_text())
    for threshold in (2,3,5):
        alerts=detect(events,threshold)
        print(json.dumps({"threshold":threshold,"scenarios":sorted({a['scenario'] for a in alerts}),**evaluate(alerts,labels)}))
    print("Default threshold evidence:")
    print(json.dumps(detect(events),indent=2))
    print("SHA256 source:",file_digest(path))
if __name__=="__main__": main()
