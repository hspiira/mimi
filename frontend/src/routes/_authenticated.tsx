import {
  createFileRoute,
  redirect,
  isRedirect,
  Outlet,
  Link,
  useNavigate,
} from '@tanstack/react-router'
import { useAuth } from '../contexts/auth'

async function checkAuth(): Promise<boolean> {
  const res = await fetch('/api/v1/auth/me', { credentials: 'include' })
  return res.ok
}

export const Route = createFileRoute('/_authenticated')({
  beforeLoad: async ({ location }) => {
    try {
      const ok = await checkAuth()
      if (!ok) {
        const redirectTo =
          location.pathname + location.search + location.hash || '/dashboard'
        throw redirect({
          to: '/',
          search: { redirect: redirectTo },
        })
      }
    } catch (err) {
      if (isRedirect(err)) throw err
      const redirectTo =
        location.pathname + location.search + location.hash || '/dashboard'
      throw redirect({
        to: '/',
        search: { redirect: redirectTo },
      })
    }
  },
  component: AuthenticatedLayout,
})

function AuthenticatedLayout() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  async function handleLogout() {
    await logout()
    navigate({ to: '/' })
  }

  return (
    <div className="flex min-h-screen flex-col bg-black">
      <aside className="fixed inset-y-0 left-0 z-10 w-56 bg-green-950">
        <div className="flex h-16 items-center px-6">
          <Link to="/dashboard" className="text-lg font-semibold text-white">
            Mimi
          </Link>
        </div>
        <nav className="flex flex-col gap-1 p-4">
          <Link
            to="/dashboard"
            activeProps={{ className: 'bg-black/30 text-green-400' }}
            inactiveProps={{ className: 'text-gray-400 hover:bg-black/20 hover:text-green-400' }}
            className="px-3 py-2 text-sm font-medium"
          >
            Dashboard
          </Link>
          <span className="px-3 py-2 text-sm font-medium text-gray-500">
            LPOs
          </span>
          <span className="px-3 py-2 text-sm font-medium text-gray-500">
            Requests
          </span>
        </nav>
        <div className="absolute bottom-0 left-0 right-0 p-4">
          <span className="block truncate px-3 py-1 text-sm text-gray-500">
            {user?.email ?? '—'}
          </span>
          <button
            type="button"
            onClick={handleLogout}
            className="mt-2 w-full px-3 py-2 text-left text-sm font-medium text-gray-400 hover:bg-black/20 hover:text-green-400"
          >
            Logout
          </button>
        </div>
      </aside>
      <main className="flex-1 pl-56">
        <div className="py-8 px-8">
          <Outlet />
        </div>
      </main>
    </div>
  )
}
