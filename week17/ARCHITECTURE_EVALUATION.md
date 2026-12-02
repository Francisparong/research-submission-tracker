# WEEK 17 - ARCHITECTURE EVALUATION

Project: Research Submission Tracker
Environment: Local Educational Prototype

## 1. System Architecture

The Research Submission Tracker uses a three-layer
application architecture:

1. Presentation Layer - Flutter Web interface
2. Application Layer - Python HTTP REST API
3. Data Layer - SQLite database

## 2. Application Components

### Flutter Web Frontend
Provides student and staff login, research submission,
reviewer assignment, revision, reminder simulation,
and summary viewing.

### Python Backend
Handles API requests, input validation, authentication,
authorization, and research workflow processing.

### SQLite Database
Stores research submissions and event records.

## 3. Security Evaluation

The backend uses password hashing, bearer-token
authentication, role-based access restrictions,
and input validation.

Session tokens are maintained in server memory.

Unauthorized staff-only requests from student
accounts are rejected with HTTP 403.

## 4. Reliability Evaluation

Local performance and recovery tests were conducted
during Week 16.

The application detects API connection errors and
can retrieve saved records after backend recovery.

A backend restart invalidates existing session tokens,
requiring users to log in again.

## 5. Strengths

- Clear separation between interface, API, and database
- Role-based access for students and staff
- Input validation and authorization controls
- Research submission and revision tracking
- Simulated reminder processing with retry handling
- Successful local UAT execution: 10 of 10 scenarios

## 6. Limitations

- Testing was performed in a local environment.
- SQLite is used for controlled demonstration data.
- Sessions are stored in backend memory.
- Reminder notifications are simulated.
- Production HTTPS deployment was not evaluated.
- External notification delivery was not verified.
- The Flutter title still displays Week 15.

## 7. Architecture Recommendation

The architecture is suitable for continued local
educational development and testing.

Before public deployment, additional security review,
backup and restore testing, production monitoring,
HTTPS configuration, and deployment verification
are required.

## 8. Conclusion

The architecture supported the tested research
submission workflows and passed all ten local
user acceptance scenarios.

However, these results do not establish full
production readiness.
