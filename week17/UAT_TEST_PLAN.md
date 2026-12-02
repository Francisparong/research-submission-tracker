# WEEK 17 - USER ACCEPTANCE TESTING PLAN

Project: Research Submission Tracker
Assessment: SA9 and AS3
Branch: week17-uat-documentation

## 1. Objective

Evaluate whether the Research Submission Tracker
supports the required student and staff workflows
using controlled demonstration data.

## 2. Test Environment

Frontend: Flutter Web
Backend: Python HTTP API
Database: SQLite
Test users: Student and Staff
Data: Fictional demonstration records only
Environment: Local development machine

## 3. Acceptance Criteria

- Authorized users can complete their assigned tasks.
- Student and staff functions respect role restrictions.
- Invalid inputs are rejected.
- Saved submissions can be retrieved.
- Reviewer assignment and revision changes are visible.
- Reminder processing reports its simulated outcome.
- Errors are displayed without exposing credentials.
- The system can recover after a local service restart.

## 4. UAT Test Cases

UAT01 - Student Login
Expected: Valid student credentials allow access.

UAT02 - Create Research Submission
Expected: A valid research submission is saved
and appears in the submission list.

UAT03 - Retrieve Saved Submission
Expected: The saved research record remains
available after refreshing the data.

UAT04 - Staff Login
Expected: Valid staff credentials allow access
to the authorized staff interface.

UAT05 - Assign Reviewer
Expected: Staff can assign a reviewer and
the submission status is updated.

UAT06 - Run Reminder
Expected: Staff can trigger a simulated reminder
and receive its processing result.

UAT07 - Submit Revision
Expected: Student can submit a revision for an
eligible record and its version is updated.

UAT08 - Invalid Input
Expected: Empty or invalid required values
are rejected with an understandable message.

UAT09 - Unauthorized Access
Expected: Students cannot perform staff-only
operations through protected API endpoints.

UAT10 - Service Recovery
Expected: An unavailable backend produces an
error, and normal access resumes after restart.

## 5. Evidence Requirements

Record screenshots of:
- The completed action or error state
- The displayed result or changed record
- The relevant terminal or API output when needed

Never include passwords, session tokens,
private keys, or real student information.

## 6. Recording Rules

Use PASS only after observing the expected result.
Use FAIL when actual behavior differs.
Use BLOCKED when the test cannot be completed.

Record any defects, approved fixes, and retest
results separately.

## 7. Final Acceptance

Tester: To be recorded
UAT date: To be recorded
Final decision: Pending test execution
