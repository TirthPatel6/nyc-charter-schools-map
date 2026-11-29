"""Saves a copy of the NYC charter school data to data/charter_schools.geojson.
Run from the repo root: python scripts/fetch_data.py"""
import json, urllib.request
URL = ("https://nysgeohub.ny.gov/arcgis/rest/services/Education/NYS_Schools/FeatureServer/3/query"
       "?where=1%3D1&outFields=*&outSR=4326&f=geojson&inSR=4326"
       "&geometryType=esriGeometryEnvelope&spatialRel=esriSpatialRelIntersects"
       "&geometry=-74.27,40.48,-73.69,40.93")
import os
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=60) as r:
    data = json.load(r)
if "error" in data or not data.get("features"):
    raise SystemExit("API returned no features / an error: " + json.dumps(data)[:300])
os.makedirs("data", exist_ok=True)
with open("data/charter_schools.geojson", "w") as f:
    json.dump(data, f)
from collections import Counter
print(len(data["features"]), "features saved to data/charter_schools.geojson")
print(Counter((x["properties"].get("COUNTY_DESC") or "?") for x in data["features"]))
