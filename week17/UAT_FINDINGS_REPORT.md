# WEEK 17 - UAT FINDINGS AND DEFECT REPORT

Project: Research Submission Tracker
Assessment: SA9 and AS3
Test environment: Local Flutter Web, Python API, SQLite
Report date: 2026-12-02

## 1. Executive Summary

Ten controlled User Acceptance Testing scenarios were
executed for the Research Submission Tracker.

Total tests: 10
Passed: 10
Not passed: 0

The tested student and staff workflows met their
defined acceptance criteria in the local environment.

## 2. UAT Results

| Test ID | Scenario | Result | Screenshot Evidence |
|---|---|---|---|
| UAT01 | Student login | PASS | W17_E03_UAT01_Student_Login_PASS.png |
| UAT02 | Create submission | PASS | W17_E03_UAT02_Create_Submission_PASS.png |
| UAT03 | Retrieve submission | PASS | W17_E03_UAT03_Retrieve_Submission_PASS.png |
| UAT04 | Staff login | PASS | W17_E04_UAT04_Staff_Login_PASS.png |
| UAT05 | Assign reviewer | PASS | W17_E04_UAT05_Assign_Reviewer_PASS.png |
| UAT06 | Run reminder | PASS | W17_E05_UAT06_Run_Reminder_PASS.png |
| UAT07 | Submit revision | PASS | W17_E06_UAT07_Submit_Revision_PASS.png |
| UAT08 | Invalid input | PASS | W17_E07_UAT08_Invalid_Input_PASS.png |
| UAT09 | Unauthorized access | PASS | W17_E08_UAT09_Unauthorized_Access_PASS.png |
| UAT10 | Service recovery | PASS | W17_E09_UAT10_Backend_Recovery_PASS.png |

## 3. Key Findings

- Student authentication and research submission worked.
- Saved records were retrieved successfully.
- Staff authentication and reviewer assignment worked.
- Simulated reminder processing returned success.
- Student revision updated the record to version 2.
- Empty required fields were rejected.
- Student requests to staff-only operations returned HTTP 403.
- The application showed an error when the backend was stopped.
- After backend restart and re-login, saved records were retrieved.

## 4. Defect and Observation Record

No unresolved functional failure was observed in the
ten completed acceptance scenarios.

Observations and limitations:

1. The application title still displays Week 15.
2. Backend restart invalidated the previous session token.
3. Manual re-login was required after restart.
4. Reminder processing was simulated; no external email
   or SMS delivery was independently verified.
5. Testing used local demonstration data only.

## 5. Recovery Findings

The backend was intentionally stopped during testing.
The Flutter application displayed an API connection error.

After restarting the backend, the health endpoint
returned HTTP 200.

The original session received HTTP 401.
After re-authentication, the student retrieved
submission #5 at version 2 with status resubmitted.

## 6. UAT Conclusion

The application passed all ten locally executed
UAT scenarios.

The result supports continued educational testing,
but does not by itself establish production readiness
or formal acceptance by an external client.

## 7. Remaining Work

- Review and document known limitations.
- Prepare API documentation.
- Complete architecture and maintenance evaluation.
- Verify screenshot evidence files.
- Commit and push Week 17 deliverables to GitHub.
