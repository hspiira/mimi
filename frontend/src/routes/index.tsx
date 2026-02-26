import { useEffect, useState } from 'react'
import { createFileRoute } from '@tanstack/react-router'

export const Route = createFileRoute('/')({
  component: Home,
})

type HealthState =
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'ok' }
  | { status: 'error'; message: string }

function Home() {
  const [health, setHealth] = useState<HealthState>({ status: 'idle' })

  useEffect(() => {
    let cancelled = false

    async function checkHealth() {
      setHealth({ status: 'loading' })
      try {
        const res = await fetch('/api/v1/health')
        if (!res.ok) {
          throw new Error(`HTTP ${res.status}`)
        }
        const data = (await res.json()) as { status?: string }
        if (!cancelled) {
          if (data.status === 'ok') {
            setHealth({ status: 'ok' })
          } else {
            setHealth({
              status: 'error',
              message: 'Unexpected response',
            })
          }
        }
      } catch (error) {
        if (!cancelled) {
          setHealth({
            status: 'error',
            message: error instanceof Error ? error.message : 'Unknown error',
          })
        }
      }
    }

    void checkHealth()

    return () => {
      cancelled = true
    }
  }, [])

  return (
    <main style={{ padding: '2rem', fontFamily: 'system-ui, sans-serif' }}>
      <h1>Mimi</h1>
      <p>LPO and procurement lifecycle management.</p>
      <section style={{ marginTop: '1.5rem' }}>
        <h2>Backend health</h2>
        {health.status === 'idle' || health.status === 'loading' ? (
          <p>Checking...</p>
        ) : null}
        {health.status === 'ok' ? <p>Backend: ok</p> : null}
        {health.status === 'error' ? (
          <p>
            Backend error:
            {' '}
            {health.message}
          </p>
        ) : null}
      </section>
    </main>
  )
}

