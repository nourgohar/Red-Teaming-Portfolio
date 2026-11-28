# Authorized use

This project is intended only for security work explicitly authorized by the asset owner. The operator is responsible for confirming permission, scope, timing, and applicable rules before any future capability is used.

## Required safeguards

- Keep the authorized target list empty until written authorization and exact scope are confirmed.
- Include only assets covered by that authorization; do not infer permission from reachability or ownership of a related domain.
- Use safe defaults and fail closed when authorization, scope, or approval is missing.
- Obtain any required human approval before actions with operational impact.
- Protect collected information, redact secrets, and follow the engagement's retention and deletion requirements.
- Stop immediately if activity leaves the approved scope or causes unexpected impact.

Phase 1 implements none of these assessment actions. Documentation is not authorization to test any system.
