# WEEK 16 - PERFORMANCE AND RELIABILITY TEST PLAN

Project: Research Submission Tracker
Branch: week16-18-development
Environment: Windows, Python Backend, Flutter Web, Chrome
Backend: 127.0.0.1:8091

OBJECTIVE
Measure local API performance, reliability, and resource usage.

ORDINARY WORKLOAD
Concurrent users: 1
Duration: 60 seconds
Target request rate: 1 request per second

PEAK WORKLOAD
Concurrent users: 5
Duration: 60 seconds
Target request rate: 5 requests per second

MEASUREMENTS
1. Average response time
2. Median (p50) response time
3. 95th percentile (p95) response time
4. Throughput (requests per second)
5. Successful and failed requests
6. CPU and memory usage
7. Health endpoint availability

TEST CONDITIONS
Use localhost and fictional data only.
Test public health and authenticated API endpoints.
Keep workload bounded to avoid uncontrolled traffic.
Record actual results and the tested environment.

LIMITATION
Local performance results do not establish production capacity.
