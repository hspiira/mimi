import { useEffect, useState } from 'react'
import { Link, createFileRoute, useNavigate } from '@tanstack/react-router'
import { useAuth } from '../contexts/auth'

const API_BASE = '/api/v1'

export const Route = createFileRoute('/login')({
  validateSearch: (search: Record<string, unknown>) => ({
    redirect: typeof search.redirect === 'string' ? search.redirect : undefined,
    error: typeof search.error === 'string' ? search.error : undefined,
  }),
  component: LoginPage,
})

function LoginPage() {
  const { user, isLoading, login } = useAuth()
  const navigate = useNavigate()
  const { redirect, error: searchError } = Route.useSearch()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [submitting, setSubmitting] = useState(false)

  useEffect(() => {
    if (searchError === 'sso_failed') setError('Microsoft sign-in failed. Try again or use email.')
    else if (searchError === 'sso_disabled') setError('Microsoft sign-in is not available.')
  }, [searchError])

  useEffect(() => {
    if (isLoading) return
    if (user != null) {
      navigate({ to: redirect ?? '/dashboard' })
    }
  }, [user, isLoading, navigate, redirect])

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    setError(null)
    setSubmitting(true)
    try {
      await login(email, password)
      navigate({ to: redirect ?? '/dashboard' })
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed')
    } finally {
      setSubmitting(false)
    }
  }

  if (isLoading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-black">
        <p className="text-gray-400">Loading...</p>
      </div>
    )
  }

  return (
    <div className="flex min-h-screen flex-col bg-black">
      <header className="bg-black">
        <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-6">
          <Link to="/" className="text-xl font-semibold text-white">
            Mimi
          </Link>
          <Link
            to="/"
            className="text-sm font-medium text-gray-400 hover:text-green-400"
          >
            Home
          </Link>
        </div>
      </header>

      <main className="flex flex-1 items-center justify-center px-6 py-12">
        <div className="w-full max-w-sm">
          <h1 className="text-2xl font-semibold text-white">Sign in</h1>
          <p className="mt-1 text-sm text-gray-400">
            Enter your email and password to continue.
          </p>
          <form onSubmit={handleSubmit} className="mt-6 space-y-4">
            {error != null ? (
              <p className="bg-green-950 border border-green-700 p-3 text-sm text-green-400">
                {error}
              </p>
            ) : null}
            <div>
              <label
                htmlFor="email"
                className="block text-sm font-medium text-gray-400"
              >
                Email
              </label>
              <input
                id="email"
                type="email"
                autoComplete="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="mt-1 block w-full border border-green-800 bg-black px-3 py-2 text-white placeholder-gray-500 focus:border-green-500 focus:outline-none focus:ring-1 focus:ring-green-500"
              />
            </div>
            <div>
              <label
                htmlFor="password"
                className="block text-sm font-medium text-gray-400"
              >
                Password
              </label>
              <input
                id="password"
                type="password"
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="mt-1 block w-full border border-green-800 bg-black px-3 py-2 text-white placeholder-gray-500 focus:border-green-500 focus:outline-none focus:ring-1 focus:ring-green-500"
              />
            </div>
            <button
              type="submit"
              disabled={submitting}
              className="w-full bg-green-950 px-4 py-2 text-sm font-medium text-green-400 hover:bg-green-900 disabled:opacity-50"
            >
              {submitting ? 'Signing in...' : 'Sign in'}
            </button>
            <div className="relative my-4">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-green-800" />
              </div>
              <div className="relative flex justify-center text-sm">
                <span className="bg-black px-2 text-gray-500">or</span>
              </div>
            </div>
            <a
              href={`${API_BASE}/auth/azure/login`}
              className="block w-full border border-green-800 bg-black px-4 py-2 text-center text-sm font-medium text-green-400 hover:bg-green-950"
            >
              Sign in with Microsoft
            </a>
          </form>
          <p className="mt-4 text-center text-sm text-gray-500">
            <Link to="/" className="hover:text-green-400">
              Back to home
            </Link>
          </p>
        </div>
      </main>
    </div>
  )
}
