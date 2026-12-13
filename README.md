# TapID – Digital Student ID & Campus Access

TapID is a digital student identification and campus access management system. Students use a mobile wallet to view their digital ID, manage their credentials, and present short-lived access tokens. Administrators manage student enrollment, issue and revoke credentials, assign building permissions, and monitor campus access activity.

**Important: NFC is simulated in this MVP.** The application does not communicate with physical NFC hardware or native NFC APIs. Instead, the mobile app sends a signed, short-lived credential token to the backend. A QR fallback is also supported. The verification architecture is designed to accommodate real NFC hardware in a future implementation.

## Technology Stack

| Layer | Technology |
|---|---|
| Mobile application | Expo, React Native, TypeScript |
| Navigation | Expo Router |
| Data fetching | React Query |
| API | Python, FastAPI, REST |
| Database | MongoDB |
| Authentication | JWT, bcrypt |
| File storage | Cloudflare R2-compatible object storage |
| Testing | Pytest, TypeScript, ESLint |

A PostgreSQL schema is retained at `backend/schema/postgres_schema.sql` as a relational reference. The current implementation uses MongoDB and FastAPI rather than the Node.js/Express and PostgreSQL/Supabase stack specified in the original project brief.

## Features

### Student application
- Authenticate using email and password.
- View a digital student ID and account information.
- Access a simulated NFC credential presentation flow.
- Use QR as an alternative credential presentation method.
- Generate short-lived, single-use access tokens.
- View access history.
- Upload and manage a student profile photo.
- Revoke a credential if a device is lost.

### Administrator application
- Manage student records and enrollment status.
- Issue and revoke student credentials.
- Assign building-specific access permissions.
- Manage campus buildings.
- View access logs and analytics.
- Monitor active credentials.
- Simulate reader verification.

### Security
- Password hashing with bcrypt.
- Signed HS256 access and tap tokens.
- Separate signing-key derivation for tap credentials.
- Configurable token expiration.
- Atomic nonce consumption to prevent replay attacks.
- Database-backed role and enrollment checks.
- Reader authentication using API keys.
- Server-side verification of building permissions.
- Private student photo access.

## Architecture

The application uses a mobile-client and REST API architecture.

```text
Expo / React Native Mobile App
             |
             | HTTPS / REST
             v
       FastAPI Backend
             |
       +-----+------+
       |            |
       v            v
    MongoDB     Object Storage
       |
       v
Access Logs, Credentials,
Students and Permissions
```

### Repository structure

```text
TapId-NFC/
├── backend/
│   ├── server.py
│   ├── schema/
│   │   └── postgres_schema.sql
│   ├── tapid/
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── models.py
│   │   ├── security.py
│   │   ├── storage.py
│   │   ├── readers.py
│   │   ├── seed.py
│   │   ├── services/
│   │   │   ├── tap_tokens.py
│   │   │   └── verification.py
│   │   └── routers/
│   └── tests/
│
├── frontend/
│   ├── app/
│   ├── src/
│   │   ├── api.ts
│   │   ├── auth.tsx
│   │   ├── theme.ts
│   │   ├── types.ts
│   │   ├── nfc/
│   │   │   └── transport.ts
│   │   └── components/
│   ├── .env.example
│   └── package.json
│
├── docs/
│   └── ARCHITECTURE.md
└── README.md
```

## Setup and Local Development

### Prerequisites

Install the following before running the project:

- Python 3.11 or later.
- Node.js and npm.
- MongoDB, either locally or through MongoDB Atlas.
- Expo-compatible development environment.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/sunlitstorm/TapId-NFC.git
cd TapId-NFC
```

### 2. Configure the backend

Create and activate a Python virtual environment:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```bash
cp .env.example .env
```

Configure the values in `backend/.env`:

| Variable | Purpose |
|---|---|
| `MONGO_URL` | MongoDB connection string |
| `DB_NAME` | Database name |
| `JWT_SECRET` | Strong random JWT signing secret |
| `ACCESS_TOKEN_MINUTES` | Access-token lifetime |
| `NFC_TOKEN_TTL_SECONDS` | Tap-token lifetime |
| `ADMIN_EMAIL` | Initial administrator email |
| `ADMIN_PASSWORD` | Initial administrator password |
| `DEMO_STUDENT_PASSWORD` | Demo student password |
| `READER_API_KEYS` | Reader authentication key |
| R2 configuration variables | Object-storage credentials and endpoint |

Use strong, unique secrets in your local environment. Never commit `.env` or expose credentials in screenshots, logs, or public documentation.

### 3. Start the backend

From the `backend` directory:

```bash
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

The API will be available at:

```text
http://localhost:8001
```

Interactive API documentation is available at:

```text
http://localhost:8001/docs
```

The backend connects to MongoDB and initializes the application database and required indexes. Demo records are seeded according to the backend seed configuration.

### 4. Configure the frontend

Open a second terminal:

```bash
cd frontend
npm install
```

Create the frontend environment file:

```bash
cp .env.example .env
```

Configure the backend URL:

```env
EXPO_PUBLIC_BACKEND_URL=http://localhost:8001
```

For a physical mobile device, replace `localhost` with your computer's local network IP address so the phone can reach the backend.

The frontend environment variable is public application configuration. Never place database passwords, JWT secrets, reader keys, or storage credentials in frontend environment variables.

### 5. Start the mobile application

```bash
npx expo start
```

Open the application using an available Expo development environment, iOS simulator, Android emulator, or compatible device.

## Running a Demo

The project includes demo administrator and student accounts created through backend seeding.

Use the credentials configured in your local backend environment. The demo accounts use the configured administrator and student passwords.

### Student workflow

1. Open the mobile application.
2. Sign in with the demo student account.
3. View the digital student ID.
4. Open the credential presentation flow.
5. Generate a short-lived access token.
6. Present the token through the simulated NFC or QR fallback flow.
7. Review the resulting access activity in the student history.

### Administrator workflow

1. Sign in using the administrator account.
2. Open the administration interface.
3. Review student records and enrollment statuses.
4. Issue or revoke student credentials.
5. Assign building permissions.
6. Inspect access logs and analytics.
7. Use the reader simulation workflow to test verification.

Actual access outcomes depend on the student's enrollment status, credential status, building configuration, and assigned permissions.

## Frontend Implementation

The mobile application is built with Expo, React Native, TypeScript, and Expo Router.

The `app/` directory contains the application routes and screens. The `src/` directory contains shared application logic:

- `api.ts`: central API communication with the FastAPI backend.
- `auth.tsx`: authentication state and user session management.
- `types.ts`: shared TypeScript data structures.
- `theme.ts`: application theme and styling configuration.
- `nfc/transport.ts`: credential transport abstraction for simulated NFC presentation.
- `components/`: reusable interface components.

React Query supports API data fetching and server-state management.

The mobile application communicates with the backend through the configured `EXPO_PUBLIC_BACKEND_URL`. Authentication tokens are attached to protected API requests, and backend authorization determines which operations each user can perform.

## REST API Overview

| Method | Endpoint | Access |
|---|---|---|
| POST | `/api/auth/register` | Public |
| POST | `/api/auth/login` | Public |
| GET | `/api/auth/me` | Authenticated |
| GET | `/api/me` | Student |
| POST | `/api/me/photo` | Student |
| POST | `/api/me/credential/token` | Student |
| POST | `/api/me/credential/revoke` | Student |
| POST | `/api/me/simulated-tap` | Student |
| GET | `/api/me/history` | Student |
| GET/PATCH | `/api/admin/students` | Admin |
| POST | `/api/admin/students/{id}/credential` | Admin |
| PUT | `/api/admin/students/{id}/permissions` | Admin |
| GET/POST | `/api/admin/buildings` | Admin |
| GET | `/api/admin/logs` | Admin |
| GET | `/api/admin/analytics` | Admin |
| POST | `/api/verify` | Authenticated reader |

See the interactive API documentation at `/docs` for request schemas and additional endpoints.

## Credential Verification and Replay Prevention

TapID uses short-lived signed tokens to represent student credentials.

The verification pipeline checks:

1. Token signature and expiration.
2. Whether the token nonce has already been consumed.
3. Building validity.
4. Credential existence and status.
5. Student enrollment status.
6. Building-specific access permissions.

Each nonce is consumed through an atomic database operation. A unique database index prevents the same nonce from being accepted twice, while a TTL index supports cleanup of expired records.

Verification attempts are recorded in access logs, including denied attempts.

The reader verification endpoint requires an `X-Reader-Key` header configured through `READER_API_KEYS`.

## Demo Results and Verification Evidence

The following results were observed during local development.

### Authentication

Both demo account login flows were tested against the running FastAPI backend.

| Account | HTTP response | Authenticated role |
|---|---|---|
| Demo administrator | 200 OK | `admin` |
| Demo student | 200 OK | `student` |

The frontend demo login buttons authenticate directly and redirect users according to their assigned roles.

### Backend test suite

The complete backend test suite was executed from the repository root:

```bash
backend/.venv/bin/python -m pytest backend/tests -q
```

Observed output:

```text
bringing up nodes...
......................................                                   [100%]
38 passed in 22.52s
```

### Frontend verification

The following checks completed successfully from the `frontend/` directory:

| Check | Command | Result |
|---|---|---|
| TypeScript | `npx tsc --noEmit` | Passed |
| Linting | `npm run lint` | Passed |
| Production export | `npx expo export --platform all` | Passed |

The Expo export successfully bundled the web, Android, and iOS applications.

### Scope of verification

These results demonstrate successful demo authentication, a passing backend test suite, frontend type and lint checks, and successful application bundling. They do not constitute a full end-to-end test of physical NFC hardware, live reader devices, or production object storage.

## Running Tests

From the repository root:

```bash
cd backend
python -m pytest tests -q
```

The test suite includes token creation and validation, expiration, tampering, signing-key separation, replay prevention, and access-control behavior.

Some integration tests require a running backend, configured environment variables, and a reachable MongoDB instance.

Frontend checks can be run from `frontend/`:

```bash
npx tsc --noEmit
npm run lint
npx expo export --platform all
```

## Extending to Real NFC

The current implementation deliberately separates credential creation, transport, and verification.

Future hardware integration can build on these extension points:

1. **Mobile transport:** Implement the `CredentialTransport` abstraction in `frontend/src/nfc/transport.ts` using suitable native NFC capabilities.
2. **Reader integration:** Implement a hardware adapter through `ReaderAdapter` in `backend/tapid/readers.py`.
3. **Backend verification:** Send presented credentials to `POST /api/verify` using an authenticated reader.

Real NFC support will require appropriate native mobile builds and compatible hardware. The existing backend verification and access-logging services are designed to remain reusable.

## Documentation

For a deeper explanation of the backend, authentication flow, verification pipeline, database design, and security boundaries, see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Project Status

TapID is an MVP demonstrating digital student identification, credential lifecycle management, role-based campus access, and replay-resistant verification.

Physical NFC hardware integration is outside the scope of the current implementation.

---

**Built with Expo, React Native, TypeScript, FastAPI, and MongoDB.**