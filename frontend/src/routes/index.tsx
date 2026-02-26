import { useEffect, useState } from 'react'
import { Link, createFileRoute } from '@tanstack/react-router'
import { useAuth } from '../contexts/auth'

/** Add GIF URLs here; one is chosen at random on load. */
const HERO_GIFS: string[] = []

function pickRandom<T>(arr: T[]): T | undefined {
  if (arr.length === 0) return undefined
  return arr[Math.floor(Math.random() * arr.length)]
}

export const Route = createFileRoute('/')({
  validateSearch: (search: Record<string, unknown>) => ({
    redirect: typeof search.redirect === 'string' ? search.redirect : undefined,
  }),
  component: Home,
})

function Home() {
  const { user } = useAuth()
  const { redirect } = Route.useSearch()
  const [heroGif, setHeroGif] = useState<string | undefined>(undefined)

  useEffect(() => {
    setHeroGif(pickRandom(HERO_GIFS))
  }, [])

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-black">
      <header className="shrink-0 bg-black">
        <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-6">
          <Link to="/" search={{ redirect }} className="text-xl font-semibold text-white">
            Mimi
          </Link>
          <nav className="flex items-center gap-6">
            {user != null ? (
              <Link
                to="/dashboard"
                className="bg-green-950 px-4 py-2 text-sm font-medium text-green-400 hover:bg-green-900"
              >
                Dashboard
              </Link>
            ) : (
              <>
                <Link
                  to="/login"
                  search={{ redirect }}
                  className="text-sm font-medium text-gray-400 hover:text-green-400"
                >
                  Sign in
                </Link>
              </>
            )}
          </nav>
        </div>
      </header>

      <main className="min-h-0 flex-1 flex flex-col bg-black">
        <div className="mx-auto flex h-full w-full max-w-6xl flex-col px-6 py-6 md:flex-row md:items-center md:gap-12 md:py-8">
          <div className="flex min-w-0 flex-1 flex-col justify-center md:py-4">
            <p className="text-xs font-medium uppercase tracking-widest text-green-400">
              LPO &amp; Procurement
            </p>
            <h1 className="mt-2 text-2xl font-normal tracking-tight text-gray-500 sm:text-3xl md:text-3xl">
              Our focus is simple,
            </h1>
            <h1 className="mt-0.5 text-3xl font-bold tracking-tight text-white sm:text-4xl md:text-5xl">
              Request to payment, under control.
            </h1>
            <p className="mt-4 max-w-lg text-sm text-gray-400 md:text-base">
              We deliver beyond your expectations: purchase requests, LPOs, deliveries and invoices in one place.
            </p>
            <div className="mt-6 flex flex-wrap gap-3">
                {user != null ? (
                  <Link
                    to="/dashboard"
                    className="bg-green-950 px-6 py-3 text-base font-medium text-green-400 hover:bg-green-900"
                  >
                    Go to dashboard
                  </Link>
                ) : (
                  <>
                    <Link
                      to="/login"
                      search={{ redirect }}
                      className="bg-green-950 px-6 py-3 text-base font-medium text-green-400 hover:bg-green-900"
                    >
                      Get started
                    </Link>
                  </>
                )}
            </div>
          </div>
          <div className="mt-6 flex shrink-0 items-center justify-center overflow-hidden bg-green-950 md:mt-0 md:min-h-0 md:min-w-[300px] md:max-w-[380px] md:self-stretch">
            {heroGif ? (
              <img
                src={heroGif}
                alt=""
                className="h-full w-full object-cover"
              />
            ) : (
              <div className="flex min-h-[240px] w-full items-center justify-center bg-green-950 text-green-400/60 md:min-h-[320px]">
                <span className="text-sm uppercase tracking-wider">GIF</span>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}
