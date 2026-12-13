# TapID Testing and Quality Assurance

This document describes the automated testing and verification performed on TapID.

## Backend Test Suite

The backend uses Pytest to test authentication, credential security, token validation, and campus access verification.

### Running the tests

From the repository root, run:

```bash
backend/.venv/bin/python -m pytest backend/tests -q
```

### Latest recorded test result

```text
bringing up nodes...
......................................                                   [100%]
38 passed in 22.52s
```

All 38 tests passed in the recorded test run.

### Test coverage areas

| Test file | Purpose |
|---|---|
| `backend/tests/conftest.py` | Shared test fixtures and configuration |
| `backend/tests/test_tapid_public_api.py` | Public API behavior and authentication-related endpoints |
| `backend/tests/test_tap_tokens.py` | Tap-token creation, signatures, expiration, and validation |
| `backend/tests/test_api_integration.py` | API integration and access-verification behavior |

The test suite exercises:

- Authentication and token handling.
- Tap-token signature validation.
- Token expiration and tampering.
- Separation of authentication and tap-token signing keys.
- Replay prevention through nonce consumption.
- Credential and enrollment checks.
- Building-specific access permissions.
- API verification behavior.

## Frontend Quality Checks

The following checks were run from the `frontend/` directory.

| Check | Command | Recorded result |
|---|---|---|
| TypeScript | `npx tsc --noEmit` | Passed |
| ESLint | `npm run lint` | Passed |
| Expo production export | `npx expo export --platform all` | Passed |

The Expo export successfully bundled the web, Android, and iOS applications.

## Authentication Verification

Both seeded demo account login flows were tested against the running backend.

| Account | HTTP status | Authenticated role |
|---|---:|---|
| Demo administrator | 200 OK | `admin` |
| Demo student | 200 OK | `student` |

## Verification Scope and Limitations

These checks demonstrate automated backend testing, frontend static checks, successful application bundling, and demo authentication.

They do not establish production readiness or full end-to-end verification with:

- Physical NFC hardware or native NFC APIs.
- Live campus reader devices.
- Production Cloudflare R2 storage.
- A deployed campus access-control environment.

NFC presentation remains simulated in the current MVP.

## Reproducibility

Test results depend on the local development environment and configuration. Backend integration tests may require configured environment variables and a reachable MongoDB instance.

Run the commands above to reproduce the checks in your own environment.
