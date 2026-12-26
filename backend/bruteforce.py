from collections import Counter
from analyze import read_logs

FAIL_CODES = {401, 403}
THRESHOLD = 3  # flag an IP with this many failed logins or more


def detect_bruteforce(path, threshold=THRESHOLD):
    fails = Counter()
    for e in read_logs(path):
        if e["parse_status"] != "success":
            continue
        if e["status"] in FAIL_CODES and "login" in e["raw_path"].lower():
            fails[e["ip"]] += 1
    return {ip: n for ip, n in fails.items() if n >= threshold}


if __name__ == "__main__":
    result = detect_bruteforce("sample_logs/access.log")
    for ip, n in result.items():
        print(ip, "->", n, "failed logins")
    print("Brute-force IPs found:", len(result))