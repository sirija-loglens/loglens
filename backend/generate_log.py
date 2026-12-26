import random

random.seed(1)
normal = ["/home", "/about", "/products?id=5", "/contact", "/login"]
sqli = [
    "/products?id=1%27%20OR%20%271%27=%271",
    "/products?id=1%20UNION%20SELECT%20username,password%20FROM%20users--",
]
ips = [f"203.0.113.{i}" for i in range(1, 51)]

with open("sample_logs/big_access.log", "w") as f:
    for i in range(200000):
        r = random.random()
        s, m, h = i % 60, (i // 60) % 60, (i // 3600) % 24
        ts = f"12/Dec/2026:{h:02d}:{m:02d}:{s:02d} +0000"
        if r < 0.01:
            ip, path, st, method = "198.51.100.7", random.choice(sqli), 200, "GET"
        elif r < 0.02:
            ip, path, st, method = "198.51.100.9", "/login", 401, "POST"
        else:
            ip = random.choice(ips)
            path = random.choice(normal)
            st = random.choice([200, 200, 200, 404])
            method = "GET"
        f.write(f'{ip} - - [{ts}] "{method} {path} HTTP/1.1" {st} {random.randint(50, 5000)}\n')

print("big_access.log created")