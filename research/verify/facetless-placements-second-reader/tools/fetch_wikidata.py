"""Fetch each QID through Special:EntityData and keep a compact record (data/wikidata-entitydata-<date>.json)."""
import json, sys, time, subprocess, datetime
qids = sys.argv[2:]
out = {}
for q in qids:
    url = f"https://www.wikidata.org/wiki/Special:EntityData/{q}.json"
    for attempt in range(3):  # curl through the environment proxy; back off on HTTP 429
        r = subprocess.run(["curl", "-s", "-m", "60", "-A", "knuth-fascicles-verify/0.1 (research script)",
                            "-w", "\n%{http_code}", url], capture_output=True, text=True, check=True)
        body, code = r.stdout.rsplit("\n", 1)
        if code == "200":
            break
        time.sleep(10 * (attempt + 1))
    else:
        sys.exit(f"{q}: HTTP {code}")
    d = json.loads(body)
    (eid, e), = d["entities"].items()
    out[q] = {
        "returned_id": eid,  # differs from q on a redirect
        "label_en": e.get("labels", {}).get("en", {}).get("value"),
        "description_en": e.get("descriptions", {}).get("en", {}).get("value"),
        "p31": [c["mainsnak"].get("datavalue", {}).get("value", {}).get("id") for c in e.get("claims", {}).get("P31", [])],
        "p279": [c["mainsnak"].get("datavalue", {}).get("value", {}).get("id") for c in e.get("claims", {}).get("P279", [])],
        "enwiki": e.get("sitelinks", {}).get("enwiki", {}).get("title"),
        "lastrevid": e.get("lastrevid"),
        "url": url,
    }
    time.sleep(1.0)
json.dump({"fetched_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "items": out},
          open(sys.argv[1], "w"), indent=1, ensure_ascii=False, sort_keys=True)
