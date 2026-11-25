# WEEK 16 - ENVIRONMENT AND CONFIGURATION COMPARISON

Project: Research Submission Tracker
Branch: week16-18-development
Evaluation Date: November 25, 2026

## 1. Week 15 Testing Configuration

Frontend: Flutter Web
Browser: Google Chrome
Backend: Python HTTP Server
API: https://localhost:8091
Transport: Local HTTPS with development certificate
Database: SQLite
Authentication: Student and Staff Demo Accounts
Testing: Unit, Integration, Security and Manual E2E

Note: Week 15 HTTPS configuration was demonstrated
previously. It is not the active Week 16 configuration.

## 2. Week 16 Testing Configuration

Frontend: Flutter Web
Browser: Google Chrome
API: http://127.0.0.1:8091
Transport: HTTP restricted to localhost
Backend: Python ThreadingHTTPServer
Database: SQLite
Workload: 1 to 5 simulated clients
Testing: Performance, Reliability and Recovery

## 3. Comparison

Week 15 focused on security hardening,
authentication and integration testing.

Week 16 measures local performance,
resource usage, service availability,
recovery and Flutter responsiveness.

The Week 16 tests use local HTTP only.
This does not establish secure public deployment.

## 4. Environment Limitations

1. Tests were performed on a local Windows machine.
2. The database contains controlled demonstration data.
3. Production hosting was not evaluated.
4. Public HTTPS deployment was not evaluated in Week 16.
5. Real network latency was not measured.
6. Local results do not prove production capacity.

## 5. Preliminary Deployment Recommendation

Status: CONDITIONALLY NOT READY FOR PUBLIC PRODUCTION

The tested local workflows are functional.
Additional deployment security, recovery procedures,
monitoring and environment verification are required.
