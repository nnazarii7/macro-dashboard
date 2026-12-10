"""Build site/data.json from raw World Bank API responses.
Usage: python3 -I build_snapshot.py RAW_DIR OUT_FILE IND1 [IND2 ...]
Format: {fetched, countries:[[iso3,name,region]], start, end,
         series:{indicator:{iso3:[v_start..v_end]}}}  (null = no data)"""
import json, sys, datetime
raw, out, inds = sys.argv[1], sys.argv[2], sys.argv[3:]
meta, rows = json.load(open(f"{raw}/countries.json"))
countries = []
for c in rows:
    region = c["region"]["value"].strip()
    countries.append([c["id"], c["name"].strip(), "Aggregate" if region == "Aggregates" else region])
start, end = 1980, 0
series, updated = {}, {}
for ind in inds:
    m, recs = json.load(open(f"{raw}/{ind}.json"))
    updated[ind] = m.get("lastupdated")
    by = {}
    for r in recs:
        if r["value"] is None or not r["countryiso3code"]:
            continue
        by.setdefault(r["countryiso3code"], {})[int(r["date"])] = round(r["value"], 3)
        end = max(end, int(r["date"]))
    series[ind] = by
for ind, by in series.items():
    series[ind] = {k: [v.get(y) for y in range(start, end + 1)] for k, v in by.items()}
known = {c[0] for c in countries}
countries = [c for c in countries if any(c[0] in s for s in series.values())]
json.dump({"fetched": datetime.date.today().isoformat(), "updated": updated,
           "start": start, "end": end, "countries": countries, "series": series},
          open(out, "w"), separators=(",", ":"))
