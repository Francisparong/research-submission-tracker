# WEEK 16 - ROLLBACK AND DEPLOYMENT READINESS PLAN

Project: Research Submission Tracker
Branch: week16-18-development
Baseline Git Tag: week15-hardened
Evaluation Date: November 25, 2026

## 1. Objective

Provide a safe recovery procedure when a new
application version causes a failure during deployment.

## 2. Recovery Reference

Last verified baseline: week15-hardened

This Git tag preserves the completed Week 15 build,
including the previously verified backend test suite.

## 3. Rollback Triggers

Consider rollback when:
- The backend fails to start.
- The health endpoint becomes unavailable.
- Authentication or authorization fails unexpectedly.
- A deployment introduces critical functional defects.
- Data integrity is threatened.

## 4. Recovery Procedure

Step 1: Stop incoming application operations.
Step 2: Record the failure and affected version.
Step 3: Preserve logs and evidence securely.
Step 4: Back up the local SQLite database.
Step 5: Verify the week15-hardened Git reference.
Step 6: Restore the approved source version in a
        separate working directory.
Step 7: Restore compatible configuration without
        exposing credentials or secrets.
Step 8: Check database compatibility before restoring.
Step 9: Run backend regression tests.
Step 10: Start the backend and verify GET /health.
Step 11: Test login and protected API operations.
Step 12: Record the recovery outcome.

Important: Do not use git reset --hard on the
active development branch. Source rollback alone
does not restore database records.

## 5. Existing Recovery Evidence

W16_E10:
Manual backend shutdown and successful restart.

W16_E12:
Flutter network failure handling and successful
data retrieval after recovery.

These tests demonstrate manual service recovery.
They do not prove a complete code-and-database rollback.

## 6. Deployment Readiness Evaluation

Local backend health monitoring: PASS
Ordinary workload: PASS
Peak workload: PASS
Protected API performance: PASS
Manual service recovery: PASS
Flutter desktop and mobile checks: PASS
Flutter network error handling: PASS

## 7. Remaining Limitations

- Production hosting has not been evaluated.
- Public HTTPS deployment has not been verified.
- Full database restore has not been rehearsed.
- Real-world traffic capacity is unknown.
- Continuous production monitoring is unavailable.
- Complete deployment rollback has not been rehearsed.

## 8. Final Recommendation

Status: NOT YET READY FOR PUBLIC PRODUCTION

The application is suitable for continued local
educational testing under controlled conditions.

Production deployment requires additional security,
database backup and restore validation, monitoring,
and deployment environment verification.
