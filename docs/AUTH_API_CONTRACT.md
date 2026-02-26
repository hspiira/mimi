# Auth API contract (frontend)

The frontend expects the following HTTP API for authentication. The backend must implement or stub these so the hero + authenticated app journey works.

## Endpoints

### POST /api/v1/auth/login

- **Request body**: `{ "email": string, "password": string }`
- **Success (200)**: Set session (e.g. `Set-Cookie` with HttpOnly session cookie) and return JSON: `{ "user": { "id": string, "email": string, ... } }`. The frontend will then call `GET /api/v1/auth/me` to refresh auth state.
- **Failure (401)**: Return 401; frontend shows inline error.

### GET /api/v1/auth/me

- **Purpose**: Determine if the current request is authenticated (session or Bearer token).
- **Success (200)**: Return JSON: `{ "user": { "id": string, "email": string, ... } }`.
- **Not authenticated (401)**: Return 401; frontend treats user as logged out and redirects to `/` when visiting protected routes.

### POST /api/v1/auth/logout

- **Purpose**: Clear the session (or invalidate token).
- **Success (200)**: Clear session cookie / server-side session; frontend then clears local state and redirects to `/`.

## Frontend behaviour

- **Cookie-based session**: If the backend sets HttpOnly cookies, the frontend does not read the token; it just calls `GET /api/v1/auth/me` with credentials (e.g. `fetch(..., { credentials: 'include' })`) and uses the response to set `user` or `null`.
- **Token in memory**: If the backend returns a token in the login response, the frontend stores it (e.g. in memory) and sends it (e.g. `Authorization: Bearer <token>`) on every request; logout discards the token.

Until the real auth implementation exists, stub endpoints may return a mock user when a placeholder cookie is present so the frontend journey can be tested end-to-end.
