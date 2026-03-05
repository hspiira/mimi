# Auth API contract (frontend)

The frontend expects the following HTTP API for authentication. The backend implements session-based auth with optional Azure AD SSO.

## Endpoints

### POST /api/v1/auth/login

- **Request body**: `{ "email": string, "password": string }`
- **Success (200)**: Set session (`Set-Cookie` with HttpOnly session cookie) and return JSON: `{ "user": { "id": string, "email": string, "roles": string[] } }`. The frontend will then call `GET /api/v1/auth/me` to refresh auth state.
- **Failure (401)**: Invalid email or password. Return 401; frontend shows inline error (generic message to avoid user enumeration).
- **Failure (403)**: Account temporarily locked after too many failed logins. Return 403; frontend shows "Account temporarily locked".
- **Failure (429)**: Too many login attempts from this IP. Return 429; frontend shows "Try again later".

### GET /api/v1/auth/me

- **Purpose**: Determine if the current request is authenticated (session cookie).
- **Success (200)**: Return JSON: `{ "user": { "id": string, "email": string, "roles": string[] } }`.
- **Not authenticated (401)**: Return 401; frontend treats user as logged out and redirects to `/` when visiting protected routes.

### POST /api/v1/auth/logout

- **Purpose**: Clear the current session and cookie.
- **Success (200)**: Clear session cookie / server-side session; frontend then clears local state and redirects to `/`.

### POST /api/v1/auth/logout-all

- **Purpose**: Revoke all sessions for the current user (e.g. "Sign out everywhere"). Requires authentication.
- **Success (200)**: All sessions for the user are deleted; session cookie cleared; return `{}`.
- **Not authenticated (401)**: Return 401.

### GET /api/v1/auth/azure/login

- **Purpose**: Start Azure AD SSO flow. Redirects the browser to Microsoft sign-in. When Azure SSO is disabled, redirects to frontend login with `?error=sso_disabled`.
- **Response**: 302 redirect to Azure or to `{frontend_url}/login?error=sso_disabled`.

### GET /api/v1/auth/azure/callback

- **Purpose**: Callback from Azure AD after sign-in. Exchanges code for tokens, finds or creates user, sets same session cookie as password login, redirects to frontend.
- **Success**: 302 redirect to `{frontend_url}` with session cookie set.
- **Failure**: 302 redirect to `{frontend_url}/login?error=sso_failed`.

## Rate limiting

- **POST /auth/login**: Limited by IP (e.g. 10 requests per minute). Returns 429 when exceeded.

## Cookie attributes

- Session cookie name from config (default `mimi_session`). HttpOnly, SameSite=Lax, Secure in production. Path `/`.

## Frontend behaviour

- **Cookie-based session**: The backend sets HttpOnly cookies. The frontend calls `GET /api/v1/auth/me` with `credentials: 'include'` and uses the response to set `user` or `null`. No token in memory.
- **Sign in with Microsoft**: Link to `GET /api/v1/auth/azure/login` (full navigation). After redirect back, the app loads and `GET /me` returns the user.
- **Query params on login**: Handle `?error=sso_failed` and `?error=sso_disabled` on the login page to show appropriate messages.
