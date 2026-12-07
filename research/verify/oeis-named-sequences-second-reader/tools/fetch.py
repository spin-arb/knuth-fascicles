"""Fetch OEIS search results (JSON) for given queries; pin raw bytes and SHA-256. Usage: fetch.py name query [name query ...]"""
import urllib.error, hashlib, sys, time, urllib.request, urllib.parse, datetime
args = sys.argv[1:]
with open("data/oeis-pins.tsv", "a") as log:
    for name, q in zip(args[::2], args[1::2]):
        url = "https://oeis.org/search?" + urllib.parse.urlencode({"q": q, "fmt": "json"})
        req = urllib.request.Request(url, headers={"User-Agent": "research-client/0.1"})
        import os
        if os.path.exists(f"data/oeis/{name}.json"): continue
        for attempt in range(4):
            try:
                body = urllib.request.urlopen(req, timeout=60).read(); break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 3: raise
                print(name, "429, waiting 60 s"); time.sleep(120)
        open(f"data/oeis/{name}.json", "wb").write(body)
        h = hashlib.sha256(body).hexdigest()
        log.write(f"{name}.json\t{url}\t{h}\t{datetime.datetime.now(datetime.UTC).isoformat(timespec='seconds')}\n")
        print(name, h[:12], len(body))
        time.sleep(30)
