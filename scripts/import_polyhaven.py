#!/usr/bin/env python3
"""Importe les métadonnées publiques Poly Haven. Aucun fichier d'asset n'est téléchargé."""
import csv, json, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
API="https://api.polyhaven.com/assets"
UA="FreeGameDevAssets/1.0 (https://github.com/Retrofall59/FreeGameDevAssets)"
TODAY=datetime.now(timezone.utc).date().isoformat()
CATALOG=ROOT/"catalog.json"
CSV_PATH=ROOT/"catalog.csv"

def get_json(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=60) as response:
        return json.load(response)

data=json.loads(CATALOG.read_text(encoding="utf-8"))
by_id={x["id"]:x for x in data.get("entries",[])}
types={"models":("3D","Modèles 3D","Blend, glTF, FBX, USD (selon disponibilité)"),
       "textures":("Textures","Textures PBR","PNG, JPG, EXR (selon disponibilité)"),
       "hdris":("HDRI","Éclairage et environnements HDR","HDR, EXR (selon disponibilité)")}
count=0
for asset_type,(category,subcategory,formats) in types.items():
    listing=get_json(f"{API}?type={asset_type}")
    for slug,meta in listing.items():
        ident="polyhaven-"+slug.lower().replace("_","-")
        name=meta.get("name") or slug.replace("_"," ").title()
        desc=meta.get("description") or f"Ressource {asset_type} libre de Poly Haven."
        authors=", ".join((meta.get("authors") or {}).keys())
        tags=", ".join((meta.get("tags") or [])[:12])
        summary=desc
        if authors: summary += " Auteur(s) : "+authors+"."
        if tags: summary += " Tags : "+tags+"."
        url=f"https://polyhaven.com/a/{slug}"
        entry={
          "id":ident,"name":"Poly Haven — "+name,"category":category,"subcategory":subcategory,
          "license":"CC0-1.0","license_short":"CC0","commercial":True,"credit_required":False,
          "formats":formats,"engines":"Any","summary":summary[:1400],
          "source_url":url,"license_url":"https://polyhaven.com/license",
          "evidence":"La documentation officielle Poly Haven confirme que tous les assets publiés sont sous CC0, utilisables commercialement et sans attribution obligatoire. Les métadonnées proviennent de l'API publique officielle. Le crédit « Powered by Poly Haven » est affiché sur ce catalogue conformément aux conditions d'utilisation de l'API.",
          "verified":TODAY,"status":"active","review_status":"publisher-policy-only",
          "source_last_seen":TODAY,"evidence_type":"polyhaven-api-metadata-plus-publisher-cc0-policy",
          "polyhaven_type":asset_type,"polyhaven_slug":slug,
          "thumbnail_url":meta.get("thumbnail_url",""),
          "download_count":meta.get("download_count",0)
        }
        by_id[ident]=entry
        count+=1

data["entries"]=sorted(by_id.values(),key=lambda x:(x.get("category",""),x.get("name","").casefold()))
data["generated"]=TODAY
data["notice"]="Catalogue de métadonnées uniquement : aucun asset tiers n'est hébergé. Les entrées Poly Haven sont importées depuis l'API officielle ; tous les assets Poly Haven sont CC0. Le crédit Powered by Poly Haven est affiché conformément aux conditions de l'API. Les autres entrées ont leur preuve propre dans chaque fiche. Toujours conserver la licence incluse dans l'archive et vérifier la page exacte avant publication."
CATALOG.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
cols=[]
for entry in data["entries"]:
    for key in entry:
        if key not in cols: cols.append(key)
with CSV_PATH.open("w",newline="",encoding="utf-8-sig") as f:
    writer=csv.DictWriter(f,fieldnames=cols)
    writer.writeheader()
    for entry in data["entries"]:
        writer.writerow({k:json.dumps(entry.get(k),ensure_ascii=False) if isinstance(entry.get(k),(dict,list)) else entry.get(k,"") for k in cols})
print(f"Poly Haven: {count} API records processed; {len(data['entries'])} catalogue entries total.")
