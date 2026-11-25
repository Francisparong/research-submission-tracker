import csv
import json
import math
import statistics
import time
from pathlib import Path
from urllib.request import urlopen

URL = "http://127.0.0.1:8091/health"
RATE = 1
DURATION = 60

output = Path("week16/evidence")
output.mkdir(parents=True, exist_ok=True)

results = []
start = time.perf_counter()

print("WEEK 16 - ORDINARY WORKLOAD TEST")
print("Target: 1 request/second for 60 seconds")

for i in range(RATE * DURATION):
    wait = start + i / RATE - time.perf_counter()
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
        print(f"Request {i + 1} error: {error}")

    duration_ms = (time.perf_counter() - begin) * 1000

    results.append({
        "request": i + 1,
        "status": status,
        "success": success,
        "response_ms": round(duration_ms, 3)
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
WEEK 16 ORDINARY WORKLOAD RESULTS
Total requests: {len(results)}
Successful requests: {passed}
Failed requests: {failed}
Average response: {statistics.mean(times):.3f} ms
Median (p50): {statistics.median(times):.3f} ms
95th percentile (p95): {times[math.ceil(len(times)*0.95)-1]:.3f} ms
Throughput: {len(results)/elapsed:.3f} requests/sec
Actual duration: {elapsed:.2f} seconds
Environment: Local HTTP, 127.0.0.1:8091
Endpoint: /health
"""

with open(output / "W16_E05_Ordinary_Results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

(output / "W16_E05_Ordinary_Summary.txt").write_text(summary)

print(summary)
