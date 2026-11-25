import csv
import json
import math
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

URL = "http://127.0.0.1:8091/health"
USERS = 5
DURATION = 60
output = Path("week16/evidence")
output.mkdir(parents=True, exist_ok=True)

start = time.perf_counter() + 0.5

def test_user(user_id):
    records = []

    for second in range(DURATION):
        wait = start + second - time.perf_counter()

        if wait > 0:
            time.sleep(wait)

        begin = time.perf_counter()
        status = 0
        success = False

        try:
            with urlopen(URL, timeout=3) as response:
                status = response.status
                data = json.loads(response.read())
                success = status == 200 and data.get("ok") is True
        except Exception as error:
            print(f"User {user_id}, request {second + 1}: {type(error).__name__}")

        elapsed_ms = (time.perf_counter() - begin) * 1000

        records.append({
            "user": user_id,
            "request": second + 1,
            "status": status,
            "success": success,
            "response_ms": round(elapsed_ms, 3)
        })

    return records

print("WEEK 16 - PEAK WORKLOAD TEST")
print("5 simulated users, 1 request/sec each, 60 seconds")
print("Target: 300 requests")

with ThreadPoolExecutor(max_workers=USERS) as pool:
    groups = list(pool.map(test_user, range(1, USERS + 1)))

results = [record for group in groups for record in group]

remaining = start + DURATION - time.perf_counter()
if remaining > 0:
    time.sleep(remaining)

elapsed = time.perf_counter() - start
times = sorted(r["response_ms"] for r in results)

passed = sum(r["success"] for r in results)
failed = len(results) - passed

summary = f"""
WEEK 16 PEAK WORKLOAD RESULTS
Total requests: {len(results)}
Successful requests: {passed}
Failed requests: {failed}
Error rate: {failed / len(results) * 100:.2f}%
Average response: {statistics.mean(times):.3f} ms
Median (p50): {statistics.median(times):.3f} ms
95th percentile (p95): {times[math.ceil(len(times)*0.95)-1]:.3f} ms
Throughput: {len(results)/elapsed:.3f} requests/sec
Actual duration: {elapsed:.2f} seconds
Simulated concurrent users: {USERS}
Environment: Local HTTP, 127.0.0.1:8091
Endpoint: /health
"""

with open(output / "W16_E06_Peak_Results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

(output / "W16_E06_Peak_Summary.txt").write_text(
    summary, encoding="utf-8"
)

print(summary)
