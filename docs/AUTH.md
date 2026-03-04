# Auth design

High-level authentication design for Mimi: password login, Azure AD SSO, session handling, and hardening.

## Overview

- **Single session model**: Both password and Azure logins produce the same kind of session (HttpOnly cookie, server-side session store). Same `GET /me` and logout contract.
- **Layers**: Domain exceptions; application use cases and protocols (IUserRepository, IPasswordHasher, ISessionStore, IAzureOAuthClient); infrastructure implements; API is thin and uses composition root only.

## Password authentication

- Passwords are hashed with **Argon2** (via `argon2-cffi`). Verification uses constant-time comparison.
- No plaintext passwords in logs or responses. Same 401 message for "wrong password" and "unknown email" to avoid user enumeration.
- **Lockout**: After N failed logins (configurable), the account is locked for a period. Failed attempts and lockout are audited.

## Session

- **Server-side**: Session token is a cryptographically random string stored in the database (`sessions` table) with `user_id` and `expires_at`. Cookie holds only the token; no sensitive data in the cookie.
- **Cookie**: HttpOnly, SameSite=Lax, Secure in production, path `/`. Name and TTL from config.
- **Sliding expiry** (optional): If enabled, each `GET /me` extends the session TTL.
- **Revoke all**: `POST /auth/logout-all` (authenticated) deletes all sessions for the current user and audits.

## Azure AD SSO

- **Flow**: Authorization code only. Backend redirects to Azure; user signs in; Azure redirects to `GET /auth/azure/callback` with `code` and `state`. Backend validates `state`, exchanges `code` for tokens, validates `id_token` with Azure JWKS, finds or creates user by `azure_oid`, creates session, sets same cookie, redirects to frontend.
- **State**: One-time random value stored in memory (single instance). For multi-instance deployments, use Redis or DB for state.
- **Config**: `AZURE_ENABLED`, `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, `AZURE_REDIRECT_URI`. Redirect URI must match the app registration in Azure Portal.

## Audit

- All auth events are appended to the audit log: `LOGIN_SUCCESS`, `LOGIN_FAILURE`, `LOGIN_LOCKED`, `LOGOUT`, `LOGOUT_ALL`, `SSO_SUCCESS`, `SSO_FAILURE`. Entity type `auth`; actor is user id or `anonymous` for failures when user is unknown.

## Rate limiting

- **POST /auth/login** is rate-limited by client IP (e.g. 10 requests per minute). Returns 429 when exceeded. Implemented in-memory; for multi-instance use a shared store (e.g. Redis).

## Environment variables

See `.env.example` for auth-related variables: session cookie name, TTL, secure/samesite, sliding expiry, lockout (max failed logins, lockout minutes), frontend URL, and optional Azure SSO settings.
