# WEEK 16 - PERFORMANCE COMPARISON AND INTERPRETATION

Project: Research Submission Tracker
Branch: week16-18-development
Environment: Windows, Python Backend, Local HTTP
Endpoint: GET /health
Test Date: November 25, 2026

## Ordinary Workload (W16_E05)

- Simulated users: 1
- Duration: 60 seconds
- Total requests: 60
- Successful requests: 60
- Failed requests: 0
- Average response: 14.118 ms
- Median (p50): 15.250 ms
- 95th percentile (p95): 25.854 ms
- Throughput: 1.000 requests/sec
- Error rate: 0%

## Peak Workload (W16_E06)

- Simulated users: 5
- Duration: 60 seconds
- Total requests: 300
- Successful requests: 300
- Failed requests: 0
- Average response: 8.886 ms
- Median (p50): 5.194 ms
- 95th percentile (p95): 23.706 ms
- Throughput: 5.000 requests/sec
- Error rate: 0%

## Resource Monitoring (W16_E07)

- Verified backend PID: 18028
- Monitoring samples: 119
- Repeated workload: 300/300 successful
- Average CPU reported: 0%
- Peak CPU reported: 0%
- Average memory: 26.96 MB
- Peak memory: 27.13 MB

## Interpretation

The local health endpoint successfully handled both
ordinary and peak workloads without request failures.

The peak test achieved five requests per second
with no observed HTTP errors.

The repeated peak test also completed successfully
while backend memory usage was monitored.

CPU samples displayed 0%, but this measurement
is insufficient to conclude that CPU utilization
was truly zero.

## Limitations

1. Tests were conducted on localhost only.
2. Only the public /health endpoint was load-tested.
3. Protected business API workflows were not load-tested.
4. Network latency and real-user traffic were not measured.
5. The results do not establish production capacity.
6. Additional reliability, recovery, and environment
   evaluation are required before deployment readiness.

## Preliminary Recommendation

The local health endpoint demonstrated acceptable
behavior for the tested request rates.

Deployment readiness remains conditional pending
protected API testing, failure recovery, Flutter Web
evaluation, and environment comparison.
