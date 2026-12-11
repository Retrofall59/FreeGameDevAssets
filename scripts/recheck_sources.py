#!/usr/bin/env python3
"""Vérifie les pages sources sans interpréter les licences ni télécharger les assets."""
import hashlib, json, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

ROOT=Path(__file__).resolve().parents[1]
catalog=json.loads((ROOT/"catalog.json").read_text(encoding="utf-8"))
hash_path=ROOT/"data/source-hashes.json"
queue_path=ROOT/"data/review-queue.json"
previous=json.loads(hash_path.read_text(encoding="utf-8")) if hash_path.exists() else {}
queue=json.loads(queue_path.read_text(encoding="utf-8")) if queue_path.exists() else []
seen=set(); current=dict(previous); alerts=[]; new_events=[]
for item in catalog["entries"]:
    for kind in ("source_url","license_url"):
        if item.get("polyhaven_type") and kind=="source_url":\n            continue  # La politique est commune ; ne pas crawler chaque page Poly Haven.\n        url=item.get(kind)
        if not url or url in seen: continue
        seen.add(url)
        try:
            req=Request(url,headers={"User-Agent":"FreeGameDevAssets-LicenceMonitor/1.0 (https://github.com/Retrofall59/FreeGameDevAssets)"})
            with urlopen(req,timeout=20) as response:
                body=response.read(2_000_000)
                digest=hashlib.sha256(body).hexdigest()
                code=response.status
            old=previous.get(url)
            current[url]={"sha256":digest,"status":code,"checked_at":time.strftime("%Y-%m-%d",time.gmtime())}
            if old and old.get("sha256")!=digest:
                alerts.append({"url":url,"asset_id":item["id"],"type":kind,"reason":"page-content-changed","date":time.strftime("%Y-%m-%d",time.gmtime()),"review_required":True})
        except (URLError,HTTPError,TimeoutError,OSError) as exc:
            alerts.append({"url":url,"asset_id":item["id"],"type":kind,"reason":"source-unreachable","detail":str(exc)[:240],"date":time.strftime("%Y-%m-%d",time.gmtime()),"review_required":True})
for alert in alerts:
    key=(alert["url"],alert["reason"])
    if not any((x.get("url"),x.get("reason"))==key and x.get("review_required") for x in queue):
        queue.append(alert); new_events.append(alert)
hash_path.parent.mkdir(exist_ok=True)
hash_path.write_text(json.dumps(current,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
queue_path.write_text(json.dumps(queue,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
history_path=ROOT/"data/review-history.jsonl"
with history_path.open("a",encoding="utf-8") as history:
    for event in new_events:
        history.write(json.dumps(event,ensure_ascii=False)+"\n")
print(f"{len(seen)} pages checked; {len(alerts)} new observations; {len(queue)} queued reviews")
