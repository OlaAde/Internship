import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchPredictionHistory } from '../data/stockApi'
import type { PredictionHistoryResponse, PredictionHistoryRow } from '../types'

function formatPct(value: number) {
  return `${(value * 100).toFixed(1)}%`
}

function BrandMark() {
  return (
    <span className="brand-mark" aria-hidden>
      <svg width="28" height="28" viewBox="0 0 32 32" fill="none">
        <rect width="32" height="32" rx="6" fill="#0B3D2E" />
        <path
          d="M6 22 L12 14 L17 18 L26 8"
          stroke="#3DDC97"
          strokeWidth="2.5"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        <circle cx="26" cy="8" r="2" fill="#F0C75E" />
      </svg>
    </span>
  )
}

function PerformanceCard({
  label,
  value,
  emphasize = false,
}: {
  label: string
  value: number
  emphasize?: boolean
}) {
  const tone = value >= 0.53 ? 'up' : value < 0.5 ? 'down' : 'neutral'
  return (
    <div className={`perf-card ${emphasize ? 'emphasize' : ''}`}>
      <p className="perf-label">{label}</p>
      <p className={`perf-value ${tone}`}>{formatPct(value)}</p>
    </div>
  )
}

function CorrectBadge({ correct }: { correct: boolean }) {
  return (
    <span className={`correct-badge ${correct ? 'yes' : 'no'}`}>
      {correct ? 'Yes' : 'No'}
    </span>
  )
}

function PredictionBadge({ value }: { value: string }) {
  const cls =
    value === 'UP' ? 'up' : value === 'DOWN' ? 'down' : 'flat'
  return <span className={`pred-badge ${cls}`}>{value}</span>
}

export default function HistoryPage() {
  const [data, setData] = useState<PredictionHistoryResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)

    fetchPredictionHistory()
      .then((payload) => {
        if (cancelled) return
        setData(payload)
        setLoading(false)
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setError(
          err instanceof Error ? err.message : 'Failed to load prediction history',
        )
        setLoading(false)
      })

    return () => {
      cancelled = true
    }
  }, [])

  const rows: PredictionHistoryRow[] = data?.predictions ?? []
  const perf = data?.performance

  return (
    <div className="app">
      <div className="atmosphere" aria-hidden />

      <header className="topbar">
        <Link className="brand" to="/" aria-label="SignalForge home">
          <BrandMark />
          <span className="brand-name">SignalForge</span>
        </Link>
        <Link to="/" className="topbar-back">
          ← Back to dashboard
        </Link>
      </header>

      <main className="dashboard history-dashboard">
        <section className="hero-panel history-hero">
          <div className="hero-copy">
            <h1 className="hero-title">
              Prediction
              <br />
              <em>History</em>
            </h1>
            <p className="hero-lede">
              Walk-forward outcomes across tickers and market regimes — so you
              can see when the model actually works.
            </p>
          </div>
        </section>

        {loading && (
          <div className="state-message loading">
            <span className="spinner" aria-hidden />
            Loading prediction history…
          </div>
        )}

        {error && (
          <div className="state-message error" role="alert">
            {error}
          </div>
        )}

        {data && perf && (
          <>
            <section className="perf-panel">
              <div className="perf-header">
                <h2 className="perf-title">{data.title}</h2>
                <p className="perf-note">{data.note}</p>
              </div>

              <div className="perf-grid">
                <PerformanceCard
                  label="Overall"
                  value={perf.overall}
                  emphasize
                />
                {Object.entries(perf.by_ticker).map(([ticker, value]) => (
                  <PerformanceCard key={ticker} label={ticker} value={value} />
                ))}
                {Object.entries(perf.by_regime).map(([regime, value]) => (
                  <PerformanceCard key={regime} label={regime} value={value} />
                ))}
              </div>

              <blockquote className="perf-insight">
                <p>
                  Now you can answer:{' '}
                  <strong>“When does SignalForge actually work?”</strong>
                </p>
                <p className="perf-insight-sub">
                  That is a much more interesting ML question than:{' '}
                  <span>“Can we get accuracy above 70%?”</span>
                </p>
              </blockquote>
            </section>

            <section className="history-table-panel">
              <div className="chart-label">
                <span>Resolved prediction log</span>
                <span>{rows.length} calls · {data.horizon} horizon</span>
              </div>

              <div className="history-table-wrap">
                <table className="history-table">
                  <thead>
                    <tr>
                      <th>Timestamp</th>
                      <th>Ticker</th>
                      <th>Prediction</th>
                      <th>Probability</th>
                      <th>Actual outcome</th>
                      <th>Correct?</th>
                      <th>Market regime</th>
                      <th>Sentiment</th>
                    </tr>
                  </thead>
                  <tbody>
                    {rows.map((row, index) => (
                      <tr key={`${row.timestamp}-${row.ticker}-${index}`}>
                        <td>{row.timestamp}</td>
                        <td className="ticker-cell">{row.ticker}</td>
                        <td>
                          <PredictionBadge value={row.prediction} />
                        </td>
                        <td>{formatPct(row.probability)}</td>
                        <td>
                          <PredictionBadge value={row.actual_outcome} />
                        </td>
                        <td>
                          <CorrectBadge correct={row.correct} />
                        </td>
                        <td>{row.market_regime}</td>
                        <td>{row.sentiment}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        )}
      </main>

      <footer className="footer">
        <p>
          Accuracy figures are walk-forward out-of-time results on resolved
          Up/Down calls. Flat is an abstain state, not a directional bet.
        </p>
      </footer>
    </div>
  )
}
