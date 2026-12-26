import time
from analyze import read_logs
from detector import detect_sqli
from bruteforce import detect_bruteforce

LOG = "sample_logs/big_access.log"

start = time.time()
total = 0
sqli = 0
for e in read_logs(LOG):
    total += 1
    if e["parse_status"] == "success" and detect_sqli(e["raw_path"]):
        sqli += 1
brute = detect_bruteforce(LOG)

print("Lines processed:", total)
print("SQL injection attempts:", sqli)
print("Brute-force IPs:", brute)
print("Time taken (seconds):", round(time.time() - start, 2))