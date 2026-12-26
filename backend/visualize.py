import os
import matplotlib
matplotlib.use("Agg")  # save charts as image files
import matplotlib.pyplot as plt
from collections import Counter
from analyze import read_logs
from detector import detect_sqli
from bruteforce import detect_bruteforce

LOG = "sample_logs/access.log"
os.makedirs("outputs", exist_ok=True)

# Count SQL injection attempts per IP
sqli_by_ip = Counter()
for e in read_logs(LOG):
    if e["parse_status"] == "success" and detect_sqli(e["raw_path"]):
        sqli_by_ip[e["ip"]] += 1

# Brute-force IPs and their failed-login counts
brute = detect_bruteforce(LOG)

# Chart 1: attack types
plt.figure(figsize=(6, 4))
plt.bar(["SQL injection", "Brute force"],
        [sum(sqli_by_ip.values()), sum(brute.values())],
        color=["#d9534f", "#f0ad4e"])
plt.title("Attack types detected")
plt.ylabel("Number of events")
plt.tight_layout()
plt.savefig("outputs/attack_types.png")
plt.close()

# Chart 2: top attacker IPs
ips = Counter()
ips.update(sqli_by_ip)
ips.update(brute)
top = ips.most_common(10)
plt.figure(figsize=(7, 4))
plt.bar([ip for ip, _ in top], [n for _, n in top], color="#0275d8")
plt.title("Top suspicious IP addresses")
plt.ylabel("Suspicious events")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("outputs/top_ips.png")
plt.close()

print("Charts saved in the outputs folder")