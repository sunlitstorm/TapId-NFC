# TapID – Digital Student ID & Campus Access (MVP)

TapID gives every student a digital ID in a mobile wallet. Students present a short-lived, single-use credential token to campus readers over **simulated NFC** or a **QR fallback**. Administrators manage enrollment, issue and revoke IDs, assign building permissions, and monitor access logs and analytics.

> **NFC is simulated.** No NFC hardware or native NFC APIs are used. The "tap" sends the signed token to the backend over HTTPS. The verification layer is modular, so real hardware can be integrated later (see [Extending to real NFC](#extending-to-real-nfc)).

## Technology Stack

| Layer | Technology |
|---|---|
| Mobile app (student and admin, role-based) | Expo, React Native, expo-router, TypeScript, React Query |
| API | Python FastAPI (REST, `/api` prefix) |
| Database | MongoDB, with unique, partial, and TTL indexes |
| Relational schema | PostgreSQL schema at `backend/schema/postgres_schema.sql` |
| File storage | Object storage for student photos |

The original project brief specified Node.js/Express and PostgreSQL/Supabase. The current implementation uses FastAPI and MongoDB. The domain design is database-engine-agnostic, and the PostgreSQL schema is retained as a reference for a potential future migration.

## Folder Structure

```text
backend/
  server.py                  # App assembly: routers, CORS, startup
  schema/postgres_schema.sql # Normalized relational schema
  tapid/
    config.py                # Environment-driven settings
    db.py                    # MongoDB client and index definitions
    models.py                # Database models and validated request schemas
    security.py              # Password hashing, JWT, role dependencies
    storage.py               # Object storage client
    readers.py               # ReaderAdapter abstraction
    seed.py                  # Admin, buildings, and demo student setup
    services/
      tap_tokens.py          # Token creation and decoding
      verification.py        # Verification pipeline and logging
    routers/
      auth.py
      student.py
      admin.py
      verify.py
      files.py
  tests/

frontend/
  app/                       # Student and admin screens
  src/
    api.ts
    auth.tsx
    theme.ts
    types.ts
    nfc/transport.ts
    components/
```

## Security Model

- **Authentication:** Email and password authentication using bcrypt. HS256 access JWTs (`typ=access`, configurable lifetime set by `ACCESS_TOKEN_MINUTES` (30 minutes in the example configuration)). User roles are re-checked against the database on every request.
- **Tap tokens:** HS256 JWTs signed with a key derived from `JWT_SECRET`, keeping session tokens separate from tap tokens. Claims include `cid`, `uid`, `sid`, `nonce`, `iat`, and `exp`. The token lifetime is configured through `NFC_TOKEN_TTL_SECONDS` (300 seconds in the example configuration).
- **Replay prevention:** Each nonce is consumed through an atomic insert into `used_nonces`, which has a unique index and TTL index. A repeated presentation returns `replay_detected`.
- **Verification order:** Signature and expiry → nonce → building → credential existence and status → student enrollment → building permission. Every attempt is logged in `verification_logs`, whether granted or denied.
- **Reader endpoint:** `POST /api/verify` requires an `X-Reader-Key` header configured through `READER_API_KEYS`. Keys are compared in constant time.
- **Lost device:** `POST /api/me/credential/revoke` immediately revokes the credential, including tokens already issued.

Secrets and environment-specific configuration are stored in `backend/.env`. The mobile app only receives the public `EXPO_PUBLIC_BACKEND_URL` configuration value.

## REST API Summary

| Method | Path | Role |
|---|---|---|
| POST | `/api/auth/register`, `/api/auth/login` | Public |
| GET | `/api/auth/me` | Any authenticated user |
| GET | `/api/me` | Student |
| POST | `/api/me/photo`, `/api/me/credential/token`, `/api/me/credential/revoke`, `/api/me/simulated-tap` | Student |
| GET | `/api/me/history` | Student |
| GET/PATCH | `/api/admin/students[/{id}]` | Admin |
| POST | `/api/admin/students/{id}/credential[/revoke]` | Admin |
| PUT | `/api/admin/students/{id}/permissions` | Admin |
| GET/POST | `/api/admin/buildings` | Admin |
| GET | `/api/admin/logs`, `/api/admin/analytics`, `/api/admin/credentials/active` | Admin |
| POST | `/api/admin/reader/simulate`, `/api/admin/reader/verify` | Admin |
| POST | `/api/verify` | Reader key |
| GET | `/api/files/students/{id}/photo` | Owner or admin |

## Extending to Real NFC

1. **Phone side:** Implement `CredentialTransport` in `frontend/src/nfc/transport.ts` using Android Host Card Emulation or Apple's NFC and Secure Element capabilities. The implementation emits the same tap token. This requires a native build rather than Expo Go.
2. **Door side:** A hardware reader implements `ReaderAdapter` in `backend/tapid/readers.py`, reads the token, and calls `POST /api/verify` with its reader key.
3. **Verification:** The existing verification service, logs, and admin UI remain unchanged.

## Running Tests

```bash
cd backend && python -m pytest tests -q
```

Unit tests cover token round-tripping, expiry, tampering, domain separation, and future-issued tokens. Integration tests cover RBAC, validation, issuance rules, granted and denied access, replay prevention, suspension, revocation, and logging.
