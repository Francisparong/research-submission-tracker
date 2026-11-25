import csv
import json
import math
import statistics
import time
from getpass import getpass
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

BASE = "http://127.0.0.1:8091"
DURATION = 60
RATE = 1

folder = Path("week16/evidence")
folder.mkdir(parents=True, exist_ok=True)

print("W16_E09 - PROTECTED API PERFORMANCE TEST")
print("Endpoint: GET /summary")
print("Workload: 1 request/sec for 60 seconds")

password = getpass("Enter local student demo password: ")

login_body = json.dumps({
    "username": "student",
    "password": password
}).encode("utf-8")

login_request = Request(
    BASE + "/login",
    data=login_body,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urlopen(login_request, timeout=5) as response:
        login_data = json.load(response)
        token = login_data["token"]
except Exception as error:
    raise SystemExit(
        f"Login failed: {type(error).__name__}. "
        "Check backend and local demo password."
    )

del password
del login_body

print("Student authentication: PASS")
print("Starting protected API workload...")

results = []
start = time.perf_counter()

for i in range(DURATION * RATE):
    delay = start + i / RATE - time.perf_counter()
    if delay > 0:
        time.sleep(delay)

    begin = time.perf_counter()
    status = 0
    success = False

    request = Request(
        BASE + "/summary",
        headers={"Authorization": "Bearer " + token},
        method="GET"
    )

    try:
        with urlopen(request, timeout=5) as response:
            status = response.status
            data = json.load(response)
            success = status == 200 and "total" in data
    except HTTPError as error:
        status = error.code
    except Exception as error:
        print(f"Request {i + 1}: {type(error).__name__}")

    results.append({
        "request": i + 1,
        "status": status,
        "success": success,
        "response_ms": round(
            (time.perf_counter() - begin) * 1000, 3
        )
    })

    if (i + 1) % 10 == 0:
        print(f"Completed {i + 1} requests")

remaining = start + DURATION - time.perf_counter()
if remaining > 0:
    time.sleep(remaining)

elapsed = time.perf_counter() - start

times = sorted(r["response_ms"] for r in results)
passed = sum(r["success"] for r in results)
failed = len(results) - passed

summary = f"""
W16_E09 - PROTECTED API RESULTS

Endpoint: GET /summary
Authenticated role: student
Total requests: {len(results)}
Successful requests: {passed}
Failed requests: {failed}
Error rate: {failed / len(results) * 100:.2f}%

Average response: {statistics.mean(times):.3f} ms
Median (p50): {statistics.median(times):.3f} ms
95th percentile (p95): {times[math.ceil(len(times)*0.95)-1]:.3f} ms
Throughput: {len(results)/elapsed:.3f} requests/sec
Actual duration: {elapsed:.2f} seconds

Environment: Local HTTP
Credentials and tokens: Not stored in evidence
"""

with open(
    folder / "W16_E09_Protected_API_Results.csv",
    "w",
    newline=""
) as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

(folder / "W16_E09_Protected_API_Summary.txt").write_text(
    summary, encoding="utf-8"
)

print(summary)
