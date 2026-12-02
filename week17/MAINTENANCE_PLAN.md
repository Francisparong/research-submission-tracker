# WEEK 17 - SYSTEM MAINTENANCE PLAN

Project: Research Submission Tracker
Environment: Local Educational Prototype
Responsible Team: Project Development Team

## 1. Maintenance Objectives

The maintenance plan aims to maintain the reliability,
security, and functionality of the Research Submission
Tracker during continued development and testing.

## 2. Maintenance Activities

### Daily - System Monitoring

- Verify the backend health endpoint.
- Check application errors and failed requests.
- Confirm that student and staff login functions work.
- Monitor research submissions and reminder processing.

### Weekly - Functional Maintenance

- Run backend regression tests.
- Execute Flutter widget tests.
- Review reported defects.
- Check authentication and role restrictions.
- Review database integrity and recent event records.

### Monthly - Preventive Maintenance

- Review Python and Flutter dependencies.
- Assess security vulnerabilities.
- Review API documentation.
- Verify that database backups can be restored.
- Evaluate application performance.

## 3. Database Maintenance

The application uses SQLite for demonstration data.

Maintenance procedures:

1. Create a consistent SQLite database backup.
2. Store backups outside the active project directory.
3. Restrict access to backups.
4. Test restoration using a separate database copy.
5. Record the backup date and verification result.

Production backup procedures require further evaluation.

## 4. Corrective Maintenance

When an error occurs:

1. Record the problem and affected feature.
2. Reproduce the issue using demonstration data.
3. Identify the cause.
4. Apply the required correction.
5. Run regression tests.
6. Document the fix and testing evidence.

## 5. Security Maintenance

- Keep demo credentials out of source code.
- Do not commit tokens, database files, or secret keys.
- Verify authorization for protected endpoints.
- Review authentication and session handling.
- Require HTTPS before public network deployment.
- Update vulnerable dependencies after compatibility tests.

## 6. Recovery Procedure

If the backend becomes unavailable:

1. Confirm the failure using GET /health.
2. Record the error and affected operations.
3. Restart the Python backend using the approved procedure.
4. Verify that GET /health returns HTTP 200.
5. Re-authenticate the user if the old token is invalid.
6. Retrieve an existing submission to verify recovery.
7. Record the result and any remaining issues.

## 7. Change and Version Control

All code changes should be tracked using Git.

Before integrating changes:

- Review the changed files.
- Run relevant automated tests.
- Update technical documentation.
- Commit the changes with a meaningful message.
- Verify the correct branch before pushing to GitHub.

Rollback procedures should be tested before production use.

## 8. Maintenance Responsibilities

Project Team:
- System testing and bug fixing
- Code maintenance and documentation
- Backup and restoration verification
- Security and dependency reviews
- Release and version management

## 9. Known Limitations

- The system currently uses local demonstration data.
- Production monitoring has not been established.
- Reminder delivery is simulated.
- Sessions may require re-login after backend restart.
- Public production deployment has not been validated.

## 10. Conclusion

The Research Submission Tracker is suitable for
continued educational development and controlled
local testing.

The maintenance plan provides procedures for
monitoring, troubleshooting, security reviews,
database recovery, and future system improvements.

The plan documents intended procedures; it does
not establish that all procedures have been
performed or verified.
