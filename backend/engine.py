import json
import os
import re
import time
from collections import Counter, defaultdict
from urllib.parse import unquote

from analyze import read_logs

BASE = os.path.dirname(os.path.abspath(__file__))
SIG_FILE = os.path.join(BASE, "signatures.json")
RANK = {"high": 3, "medium": 2, "low": 1}
FAIL_CODES = {401, 403}


def load_signatures():
    with open(SIG_FILE, "r", encoding="utf-8") as f:
        sigs = json.load(f)
    for s in sigs:
        s["regex"] = re.compile(s["pattern"], re.I)
    return sigs


def analyze_file(path, brute_threshold=3):
    start = time.time()
    sigs = load_signatures()
    total = parsed = 0
    by_type, by_ip, by_hour = Counter(), Counter(), Counter()
    fails = Counter()
    fail_hours = defaultdict(Counter)
    findings = []

    for e in read_logs(path):
        total += 1
        if e["parse_status"] != "success":
            continue
        parsed += 1
        hour = (e.get("timestamp_utc") or "")[:13]
        decoded = unquote(e["raw_path"])

        matched = [s for s in sigs if s["regex"].search(decoded)]
        if matched:
            for t in {s["type"] for s in matched}:
                by_type[t] += 1
            by_ip[e["ip"]] += 1
            by_hour[hour] += 1
            if len(findings) < 200:
                findings.append({
                    "ip": e["ip"],
                    "time": e.get("timestamp_utc"),
                    "path": decoded,
                    "types": sorted({s["type"] for s in matched}),
                    "severity": max((s["severity"] for s in matched),
                                    key=lambda x: RANK[x]),
                })

        if e["status"] in FAIL_CODES and "login" in e["raw_path"].lower():
            fails[e["ip"]] += 1
            fail_hours[e["ip"]][hour] += 1

    brute = {ip: n for ip, n in fails.items() if n >= brute_threshold}
    for ip, n in brute.items():
        by_ip[ip] += n
        by_hour.update(fail_hours[ip])
    if brute:
        by_type["brute_force"] = sum(brute.values())

    return {
        "summary": {
            "total_lines": total,
            "parsed_lines": parsed,
            "invalid_lines": total - parsed,
            "attacks_by_type": dict(by_type),
            "seconds": round(time.time() - start, 2),
        },
        "top_attackers": [{"ip": ip, "events": n}
                          for ip, n in by_ip.most_common(10)],
        "timeline": [{"hour": h, "events": n}
                     for h, n in sorted(by_hour.items())],
        "brute_force_ips": brute,
        "findings": findings,
    }


if __name__ == "__main__":
    result = analyze_file("sample_logs/access.log")
    print(json.dumps(result, indent=2))