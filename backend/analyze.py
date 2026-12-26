from parser import parse_log_line


def read_logs(path):
    # Reads one line at a time, so even a huge file won't crash
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if line:
                yield parse_log_line(line)


if __name__ == "__main__":
    total = 0
    ok = 0
    for entry in read_logs("sample_logs/access.log"):
        total += 1
        if entry["parse_status"] == "success":
            ok += 1

    print("Total lines:", total)
    print("Parsed successfully:", ok)
    print("Invalid:", total - ok)