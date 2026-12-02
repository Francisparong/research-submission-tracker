# WEEK 17 - FINAL SOLUTION EVALUATION

Project: Research Submission Tracker
Environment: Local Educational Prototype

## 1. Executive Summary

The Research Submission Tracker is a prototype system
developed to support research submission tracking,
reviewer assignment, revision management, and
simulated reminder processing.

The project uses Flutter Web, Python, and SQLite.

## 2. System Functionality

The system provides:

- Student and staff authentication
- Research submission and retrieval
- Reviewer assignment by authorized staff
- Research revision tracking
- Simulated deadline reminder processing
- Submission status summaries
- Role-based access restrictions

## 3. Testing and Evaluation

### Week 15 - Functional Testing

Backend unit and integration checks were performed.
The recorded backend test suite completed 20 tests.

Flutter widget testing also passed its basic
login-interface smoke test.

### Week 16 - Performance and Reliability

Local HTTP workload testing was conducted.

The peak health-endpoint test completed 300 requests
successfully, with no failed requests in the test.

Protected API testing completed 60 successful
requests to the authenticated summary endpoint.

These results apply to the tested local environment
and do not establish production capacity.

### Week 17 - User Acceptance Testing

Total UAT scenarios: 10
Passed scenarios: 10
Other results: 0

The scenarios included login, submission, retrieval,
reviewer assignment, reminder simulation, revision,
validation, authorization, and service recovery.

## 4. System Strengths

- Functional student and staff workflows
- Input validation for required fields
- Role-based API authorization
- Research version tracking
- Successful local workload testing
- Recovery of saved records after backend restart
- Supporting test evidence and documentation

## 5. Identified Limitations

1. The application has only been evaluated locally.
2. Public production deployment remains unverified.
3. Reminder delivery is simulated.
4. Previous tokens may become invalid after restart.
5. Users may need to log in again after recovery.
6. The Flutter application title still shows Week 15.
7. Production backup, monitoring, and recovery
   procedures require further validation.

## 6. Overall Evaluation

The Research Submission Tracker met the acceptance
criteria for all ten recorded local UAT scenarios.

The system demonstrates the required educational
workflows under controlled testing conditions.

However, successful local testing does not
establish readiness for public production use.

## 7. Recommendations

- Improve session recovery and user feedback.
- Update the application title and documentation.
- Continue regression and security testing.
- Validate database backup and restoration.
- Evaluate HTTPS deployment and production monitoring.
- Test notification delivery if external services
  are introduced.

## 8. Conclusion

The Research Submission Tracker successfully
demonstrated its core features in local testing.

The completed evaluation supports continued
development and educational demonstration.

Additional deployment, security, and operational
testing is required before public production use.
