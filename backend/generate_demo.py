import random

random.seed(7)
normal_ips = [f"10.0.0.{i}" for i in range(1, 30)]
normal = ["/home", "/about", "/products?id=5", "/contact", "/blog", "/login"]
attacks = [
    ("45.155.205.10", "/products?id=1%27%20OR%20%271%27=%271", 200, "GET"),
    ("45.155.205.10", "/products?id=1%20UNION%20SELECT%20username,password%20FROM%20users--", 500, "GET"),
    ("91.240.118.22", "/search?q=%3Cscript%3Ealert(1)%3C/script%3E", 200, "GET"),
    ("185.220.101.5", "/download?file=../../../../etc/passwd", 404, "GET"),
    ("103.77.192.8", "/login", 401, "POST"),
]
N = 3000
with open("sample_logs/demo.log", "w") as f:
    for i in range(N):
        sec = i * (8 * 3600) // N
        h, m, s = 6 + sec // 3600, (sec % 3600) // 60, sec % 60
        p = 0.12 if h in (10, 11) else 0.03
        if random.random() < p:
            ip, path, st, method = random.choice(attacks)
        else:
            ip, path, method = random.choice(normal_ips), random.choice(normal), "GET"
            st = random.choice([200, 200, 200, 404])
        f.write(f'{ip} - - [12/Dec/2026:{h:02d}:{m:02d}:{s:02d} +0000] '
                f'"{method} {path} HTTP/1.1" {st} {random.randint(50, 5000)}\n')
print("demo.log created")