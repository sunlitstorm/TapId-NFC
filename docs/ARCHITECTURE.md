# TapID Architecture

## 1. System Overview

TapID is a mobile digital student identification and campus access system.

The application has three main components:

- **Mobile client:** An Expo and React Native application with student and administrator interfaces.
- **Backend API:** A Python FastAPI service that handles authentication, credential issuance, access verification, permissions, and audit logging.
- **Data and object storage:** MongoDB stores application records. Cloudflare R2 provides S3-compatible object storage for student photos.

The current MVP simulates NFC presentation. It does not communicate with physical NFC hardware or use native NFC APIs. A QR fallback is also available.

## 2. Request and Data Flow

### Authentication

1. A user submits their email and password through the mobile client.
2. The client sends the credentials to the authentication API.
3. The backend verifies the password and issues an access JWT.
4. Protected requests include the access token.
5. The backend validates the token and checks the user's current role against the database.

### Credential issuance and presentation

1. An authenticated student requests a tap credential.
2. The backend creates a short-lived, signed JWT containing the credential and student identifiers, a nonce, and timing claims.
3. The mobile client presents the token through the simulated NFC transport or QR fallback.
4. The reader sends the token to the verification endpoint.
5. The backend validates the token, consumes its nonce, and checks the credential, enrollment status, building, and permission.
6. The backend records the verification result and returns an access decision.

### Replay prevention

The verification service stores consumed nonces in MongoDB.

A unique index prevents the same nonce from being inserted more than once. A TTL index allows expired nonce records to be cleaned up automatically.

This makes a repeated presentation detectable even when the original token has not yet expired.

### Student photo storage

The backend accepts supported image uploads, validates the content type and size, and stores the image in S3-compatible object storage.

MongoDB stores the associated object path rather than the image bytes. Photo retrieval is handled through an authenticated backend endpoint.

The configured storage provider for this implementation is Cloudflare R2. A live bucket and valid credentials are required for end-to-end storage testing.

## 3. Backend Organization

| Module | Responsibility |
|---|---|
| `backend/server.py` | FastAPI application assembly, router registration, CORS, startup |
| `backend/tapid/config.py` | Environment-driven application settings |
| `backend/tapid/db.py` | MongoDB connection and index definitions |
| `backend/tapid/models.py` | Data models and request validation |
| `backend/tapid/security.py` | Password hashing, access JWTs, role dependencies |
| `backend/tapid/storage.py` | S3-compatible object storage operations |
| `backend/tapid/readers.py` | Reader adapter abstraction |
| `backend/tapid/services/tap_tokens.py` | Tap token creation and decoding |
| `backend/tapid/services/verification.py` | Access verification and decision logging |
| `backend/tapid/routers/` | Authentication, student, administrator, verification, and file endpoints |

## 4. Frontend Organization

The frontend uses Expo, React Native, TypeScript, and expo-router.

- `frontend/app/` contains application routes and screens.
- `frontend/src/api.ts` centralizes API communication.
- `frontend/src/auth.tsx` manages authentication state.
- `frontend/src/types.ts` defines shared frontend types.
- `frontend/src/nfc/transport.ts` defines the credential transport boundary.
- `frontend/src/components/` contains reusable interface components.

The transport abstraction separates credential presentation from the backend verification process.

## 5. Security Boundaries

- Passwords are hashed using bcrypt.
- Access JWTs and tap credentials use separate signing-key derivation.
- Tap credentials have a configurable expiration.
- Nonces are consumed atomically to prevent replay.
- User roles and account status are checked server-side.
- Reader verification requires a configured reader API key.
- Photo access is mediated by an authenticated API endpoint.
- Environment secrets remain on the backend and must not be committed to Git.

The mobile application receives only the public backend URL through its Expo environment configuration.

## 6. Real NFC Extension

Physical NFC support is not implemented in the current MVP.

The intended extension points are:

- **Phone:** Implement the existing `CredentialTransport` boundary with a native NFC implementation.
- **Reader:** Implement the `ReaderAdapter` interface for physical reader hardware.
- **Verification:** Continue using the existing backend verification endpoint and service.

The backend verification rules and access logging can remain independent of the physical transport.

## 7. Important Implementation Distinctions

The original project brief described a Node.js/Express and PostgreSQL/Supabase stack. The current application uses FastAPI and MongoDB.

A PostgreSQL schema is retained at `backend/schema/postgres_schema.sql` as a relational reference. It should not be mistaken for the database currently used at runtime.
EOF