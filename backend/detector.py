import re
from urllib.parse import unquote
from analyze import read_logs

SQLI_PATTERNS = {
    "OR 1=1 tautology": re.compile(r"\bor\b\s+['\"]?\d+['\"]?\s*=\s*['\"]?\d+", re.I),
    "UNION SELECT": re.compile(r"\bunion\b.+\bselect\b", re.I),
    "SQL comment": re.compile(r"--"),
    "DROP TABLE": re.compile(r"\bdrop\s+table\b", re.I),
}


def detect_sqli(raw_path):
    decoded = unquote(raw_path)  # turns %27 into ' etc.
    return [name for name, pat in SQLI_PATTERNS.items() if pat.search(decoded)]


if __name__ == "__main__":
    found = 0
    for entry in read_logs("sample_logs/access.log"):
        if entry["parse_status"] != "success":
            continue
        hits = detect_sqli(entry["raw_path"])
        if hits:
            found += 1
            print(entry["ip"], entry["raw_path"], "->", hits)
    print("SQL injection attempts found:", found)