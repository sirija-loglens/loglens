from parser import parse_log_line

# Test 1: Valid log
valid_log = '192.0.2.10 - - [12/Dec/2026:09:00:00 +0000] "GET /home HTTP/1.1" 200 120'

# Test 2: Invalid log
invalid_log = "This is not a valid Apache log"

# Test 3: Log without user agent (failed login)
clf_log = '192.0.2.15 - - [12/Dec/2026:09:05:00 +0000] "GET /login HTTP/1.1" 401 50'

print("TEST 1 - Valid log:")
print(parse_log_line(valid_log))

print("\nTEST 2 - Invalid log:")
print(parse_log_line(invalid_log))

print("\nTEST 3 - Log without user agent:")
print(parse_log_line(clf_log))