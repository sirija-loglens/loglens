# LogLens - Simplified Security Log Analysis

*Author:* Sirija

*Course:* BSc Forensic Science (2nd year) | Persevex - Master Cybersecurity

**Live demo:** https://loglens-74go.onrender.com

**GitHub:** https://github.com/sirija-loglens/loglens

## About
LogLens is an automated log analysis tool. It reads Apache/Nginx access logs
and detects common attack patterns: SQL injection and brute-force logins.
It uses regex-based pattern matching, processes large files line by line,
and visualizes the results as charts.

## Features
- Parses log lines into fields (IP, time, method, path, status, bytes)
- Handles invalid or incomplete lines safely
- Detects SQL injection using regex (OR 1=1, UNION SELECT, SQL comments, DROP TABLE)
- Decodes URL-encoded payloads (%27, %20) before matching
- Detects brute force: repeated failed logins (401/403) from the same IP
- Reads files line by line, so large files do not crash the program
- Creates charts of attack types and top suspicious IPs

## Project Structure

backend/
  parser.py        - parses one log line
  analyze.py       - reads a log file line by line
  detector.py      - SQL injection detection
  bruteforce.py    - brute-force detection
  visualize.py     - creates the charts
  generate_log.py  - creates a 200,000-line test log
  benchmark.py     - measures speed on the large log
  check_parser.py  - parser tests
sample_logs/       - sample and large test logs
outputs/           - generated charts
docs/              - screenshots


## How to Run
1. Activate the virtual environment: .venv\Scripts\Activate.ps1
2. Install the chart library: pip install matplotlib
3. Run each tool:

python backend\check_parser.py
python backend\detector.py
python backend\bruteforce.py
python backend\visualize.py
python backend\generate_log.py
python backend\benchmark.py


## Results
- Sample log (6 lines): 2 SQL injection attempts, 1 brute-force IP (3 failed logins)
- Large log (200,000 lines): 2004 SQL injection attempts, 1 brute-force IP
  (2026 failed logins), processed in about 8.85 seconds
- Charts are saved in outputs/

## Limitations and Future Work
- Brute-force rule counts failures per IP only; a time window could be added
- Regex rules can give false positives or miss new attack styles
- Only the request path is checked, not POST data or headers
- Could add more attack types (XSS, directory traversal)