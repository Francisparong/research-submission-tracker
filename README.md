# Research Submission Tracker — Project 28 | Weeks 13–18

A **local educational prototype** for research submission tracking, built with **Flutter Web**, a **Python REST-style HTTP API**, and **SQLite**. The project demonstrates student and staff workflows, login, role-based authorization, simulated reminder processing, automated testing, performance and service recovery, user acceptance testing (UAT), and final documentation.

**Project status:** Weeks 13–18 local activities and evidence completed. **Not production-ready.** Use only fictional student information.

> Note: The current Flutter application header still says **“Week 15.”** This is a UI label left unchanged during later evidence collection; Weeks 16–18 are documented in their respective folders.

## Project architecture

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | Flutter Web (Dart) | Student/staff interface |
| Backend | Python standard-library `ThreadingHTTPServer` | API, validation, authentication, authorization |
| Data | SQLite | Local submissions and event records |
| Testing | Python `unittest`, Flutter widget tests, manual browser/UAT | Regression and acceptance checks |
| Version control | Git / GitHub | Milestone branches and evidence |

## Requirements and local setup

Requirements: Python 3.10+, Flutter SDK, Chrome, and an internet connection for the first Flutter dependency installation.

### Start backend

From the repository root, in VS Code PowerShell:

```powershell
cd backend
python server.py
```

If local demo passwords are not already set using `TRACKER_STUDENT_PASSWORD` and `TRACKER_STAFF_PASSWORD`, the backend requests them interactively. Provide **different passwords of 12–128 characters**. The password inputs are not echoed to the screen. **Never put passwords in source files, screenshots, terminal logs, or commits.**

By default the API listens at `http://127.0.0.1:8091`, restricted to localhost. In a separate terminal:

```powershell
curl.exe http://127.0.0.1:8091/health
```

Expected result while running: a JSON response containing `"ok": true`, with HTTP status 200.

### Start Flutter Web

In another terminal, from the repository root:

```powershell
cd flutter_web
flutter pub get
flutter run -d chrome
```

Flutter selects a free development port automatically. The current Flutter Web app uses `http://127.0.0.1:8091` as its default API URL.

For optional **local HTTPS development**, configure `TRACKER_TLS_CERT` and `TRACKER_TLS_KEY` in the backend environment using a locally trusted certificate, and point Flutter to the matching HTTPS URL:

```powershell
flutter run -d chrome --dart-define=TRACKER_API_BASE=https://localhost:8091
```

Do not mix the default local HTTP frontend configuration with an HTTPS-only backend. The Week 16–18 evidence uses localhost HTTP; this does not establish secure public deployment.

## Main features

- **Student:** authenticated login, create fictional research submissions, retrieve submissions, submit revised versions, refresh summary, log out.
- **Staff:** authenticated login, assign reviewer/deadline, run simulated reminder processing, inspect summaries, log out.
- **Security:** hashed demo passwords, bearer-token sessions, role-based API access, validation, unauthorized access rejection.
- **Event-driven simulation:** version and reviewer-assignment events, deadline reminders, transient failure recovery, and `manual_review` after three unsuccessful attempts.
- **Service recovery:** frontend handles backend unavailability and can retrieve saved demo data after backend restart and re-login.

**Notifications are simulated local events, not actual sent emails or SMS messages.** Session data is held in server memory; restarting the backend invalidates previously issued tokens.

## API endpoints

| Method | Endpoint | Usage |
|---|---|---|
| GET | `/health` | Public local health check |
| POST | `/login` | Student/staff login |
| POST | `/logout` | Invalidate session |
| GET | `/submissions` | Retrieve authorized submissions |
| POST | `/submissions` | Student creates submission |
| GET | `/summary` | Authorized summary |
| GET | `/events` | Authorized event records |
| POST | `/assign` | Staff reviewer and deadline assignment |
| POST | `/revision` | Student submits revision |
| POST | `/automation/run` | Staff triggers simulated reminder |

See the [Week 17 OpenAPI specification](week17/api_docs/openapi.yaml) for API documentation. Protected business endpoints require bearer-token authentication; student access to staff-only actions is rejected.

## Milestones: Weeks 13–18

| Week | Focus | Documented outcome |
|---|---|---|
| **13** | Initial research submission and reviewer workflows; event logging; notification simulation | Initial local prototype and evidence |
| **14** | Authentication, role-based access, server-side security, local HTTPS demonstration | Local security testing and protected API integration |
| **15** | Regression tests and security hardening | **20/20 backend tests passed**; **1/1 Flutter widget test passed** |
| **16** | Performance, reliability, recovery and deployment evaluation | Local workload tests and documented recovery/rollback plan |
| **17** | UAT, architecture, API documentation and maintenance planning | **10/10 controlled local UAT scenarios passed** |
| **18** | Final workflows, security checks, failure/recovery, testing and evidence submission | **20/20 backend regression tests** and **1/1 Flutter widget test** passed; GitHub evidence uploaded |

### Week 16 — Performance and recovery

The [Week 16 performance comparison](week16/PERFORMANCE_COMPARISON.md) reports local measurements on `GET /health`:

| Workload | Successful requests | Rate | p95 response |
|---|---:|---:|---:|
| Ordinary: 1 simulated client, 60 seconds | 60/60 | 1 req/s | 25.854 ms |
| Peak: 5 simulated clients, 60 seconds | 300/300 | 5 req/s | 23.706 ms |

Additional references: [environment comparison](week16/ENVIRONMENT_COMPARISON.md) and [rollback/deployment-readiness plan](week16/ROLLBACK_DEPLOYMENT_PLAN.md). These tests were performed locally and **do not demonstrate real production traffic capacity**.

### Week 17 — User acceptance testing

The [UAT findings report](week17/UAT_FINDINGS_REPORT.md) records **10/10 successful controlled local scenarios**, covering student login, create/retrieve submission, staff login, reviewer assignment, simulated reminders, revisions, invalid-input rejection, authorization restrictions, and recovery.

Additional files: [UAT results CSV](week17/UAT_RESULTS.csv), [architecture evaluation](week17/ARCHITECTURE_EVALUATION.md), and [OpenAPI documentation](week17/api_docs/openapi.yaml). This is not formal acceptance by an external client.

### Week 18 — Final defense evidence

The final screenshots document:

- Git branch and baseline verification.
- Python backend regression and Flutter widget checks.
- Student submission #6, staff reviewer assignment and reminder processing.
- Student revision to version 2.
- Invalid-input rejection and unauthenticated access rejection (HTTP 401).
- Intentional backend shutdown (`HTTP 000`) and verified recovery (`HTTP 200`).
- Final Git/project verification.

Files on this branch:

- [Week 18 evidence screenshots](week18/evidence/screenshots) — **17 primary screenshots** and supplementary originals.
- [Week 18 screenshot index](week18/W18_EVIDENCE_INDEX.csv).
- [Week 18 Word report](week18/portfolio/Week18_Francis_Ian_Parong_Screenshot_Evidence_Report.docx).

## Run the regression tests

From the repository root:

```powershell
python -m unittest discover -s backend -p "test_week15.py" -v
```

For Flutter:

```powershell
cd flutter_web
flutter test test/widget_test.dart
```

The automated Flutter widget test covers **login UI rendering only**, not the entire browser workflow. Week 17 UAT and Week 18 screenshots demonstrate other local operations separately. The Week 14 `test_security.py` script may require configured demo credentials and a running compatible local backend.

## Known limitations and safety

1. **Local educational prototype:** public deployment, production security, and realistic network/load testing have not been established.
2. **No real email or SMS:** reminder delivery is simulated and logged locally.
3. **In-memory sessions:** backend restart requires new login.
4. **Database and rollback:** SQLite is used locally; full production backup/restore and end-to-end deployment rollback are unverified.
5. **UI label:** Flutter still displays “Week 15”; later milestone files document Weeks 16–18.
6. **Privacy and evidence:** use fictitious names; do not publish private databases, `.env` files, real credentials, session tokens, local certificate keys, or personal student records. Preserve genuine original screenshots and results.

## Repository and submission

**Completed Weeks 13–18 milestone branch:** [week18-final-defense](https://github.com/Francisparong/research-submission-tracker/tree/week18-final-defense).

**Week 18 submission folder:** [week18](week18).

The default `main` branch may still show earlier Week 13 material until the milestone branch is separately reviewed and merged. When submitting, use the Week 18 branch link unless your instructor specifically requests `main`.
