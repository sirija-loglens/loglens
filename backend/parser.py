import re
from datetime import datetime,timezone


LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ '
    r'\[(?P<timestamp>[^\]]+)\] '
    r'"(?P<request>[^"]*)" '
    r'(?P<status>\d{3}) '
    r'(?P<bytes>\S+)'
    r'(?: "(?P<referer>[^"])" "(?P<user_agent>[^"])")?'
)


def parse_log_line(line):
    match = LOG_PATTERN.match(line.strip())

    if not match:
        return {
            "parse_status": "invalid"
        }

    data = match.groupdict()

    request_parts = data["request"].split(" ", 2)

    if len(request_parts) < 2:
        return {
            "parse_status": "invalid"
        }

    try:
        timestamp = datetime.strptime(
            data["timestamp"],
            "%d/%b/%Y:%H:%M:%S %z"
        )
    except ValueError:
        return {
            "parse_status": "invalid"
        }

    return {
        "ip": data["ip"],
        "timestamp_utc": timestamp.astimezone(timezone.utc).isoformat(),
        "method": request_parts[0],
        "raw_path": request_parts[1],
        "status": int(data["status"]),
        "bytes": None if data["bytes"] == "-" else int(data["bytes"]),
        "user_agent": data["user_agent"],
        "parse_status": "success"
    }