import { useEffect, useState, useTransition } from 'react'
import { Link } from 'react-router-dom'
import { PriceChart } from '../components/PriceChart'
import { PredictionPanel } from '../components/PredictionPanel'
import { QuoteSummary } from '../components/QuoteSummary'
import { SentimentPanel } from '../components/SentimentPanel'
import { TickerSelector } from '../components/TickerSelector'
import {
  fetchPrediction,
  fetchSentiment,
  fetchStockQuote,
} from '../data/stockApi'
import type { PredictionResult, SentimentSummary, StockQuote } from '../types'

export default function DashboardPage() {
  const [symbol, setSymbol] = useState('AAPL')
  const [quote, setQuote] = useState<StockQuote | null>(null)
  const [prediction, setPrediction] = useState<PredictionResult | null>(null)
  const [sentiment, setSentiment] = useState<SentimentSummary | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [predictionError, setPredictionError] = useState<string | null>(null)
  const [sentimentError, setSentimentError] = useState<string | null>(null)
  const [isPending, startTransition] = useTransition()
  const [loading, setLoading] = useState(true)
  const [predictionLoading, setPredictionLoading] = useState(true)
  const [sentimentLoading, setSentimentLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setPredictionLoading(true)
    setSentimentLoading(true)
    setError(null)
    setPredictionError(null)
    setSentimentError(null)

    fetchStockQuote(symbol)
      .then((data) => {
        if (cancelled) return
        startTransition(() => {
          setQuote(data)
          setLoading(false)
        })
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setError(err instanceof Error ? err.message : 'Failed to load quote')
        setLoading(false)
      })

    fetchPrediction(symbol)
      .then((data) => {
        if (cancelled) return
        setPrediction(data)
        setPredictionLoading(false)
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setPrediction(null)
        setPredictionError(
          err instanceof Error ? err.message : 'Failed to load prediction',
        )
        setPredictionLoading(false)
      })

    fetchSentiment(symbol)
      .then((data) => {
        if (cancelled) return
        setSentiment(data)
        setSentimentLoading(false)
      })
      .catch((err: unknown) => {
        if (cancelled) return
        setSentiment(null)
        setSentimentError(
          err instanceof Error ? err.message : 'Failed to load sentiment',
        )
        setSentimentLoading(false)
      })

    return () => {
      cancelled = true
    }
  }, [symbol])

  const isPositive = (quote?.change ?? 0) >= 0
  const showChart = quote && !error

  return (
    <div className="app">
      <div className="atmosphere" aria-hidden />

      <header className="topbar">
        <Link className="brand" to="/" aria-label="SignalForge home">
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
          <span className="brand-name">SignalForge</span>
        </Link>
        <p className="topbar-tagline">Market foresight for active investors</p>
      </header>

      <main className="dashboard">
        <section className="hero-panel">
          <div className="hero-copy">
            <h1 className="hero-title">
              Interactive
              <br />
              <em>Ticker Dashboard</em>
            </h1>
            <p className="hero-lede">
              Select a watchlist ticker to load a 14-day chart, the latest 10
              headline sentiments, and a 48-hour Up / Flat / Down forecast.
            </p>
          </div>
          <TickerSelector
            value={symbol}
            onChange={setSymbol}
            disabled={loading && !quote}
          />
        </section>

        <section className="chart-panel" aria-live="polite">
          {error && (
            <div className="state-message error" role="alert">
              {error}
            </div>
          )}

          {loading && !quote && (
            <div className="state-message loading">
              <span className="spinner" aria-hidden />
              Loading {symbol}…
            </div>
          )}

          {showChart && (
            <>
              <div className={`chart-header ${isPending || loading ? 'dimmed' : ''}`}>
                <QuoteSummary quote={quote} />
              </div>
              <div className={`chart-frame ${isPending || loading ? 'dimmed' : ''}`}>
                <div className="chart-label">
                  <span>Close price</span>
                  <span>14 trading days</span>
                </div>
                <div className="chart-body">
                  <PriceChart data={quote.history} isPositive={isPositive} />
                </div>
              </div>
            </>
          )}
        </section>

        <section className="insight-grid insight-grid-stacked" aria-live="polite">
          <PredictionPanel
            prediction={prediction}
            loading={predictionLoading}
            error={predictionError}
          />
          <SentimentPanel
            sentiment={sentiment}
            loading={sentimentLoading}
            error={sentimentError}
          />
        </section>

        <section className="history-cta">
          <Link to="/history" className="history-cta-button">
            View Prediction History
          </Link>
          <p className="history-cta-hint">
            See when SignalForge works — by ticker, regime, and resolved calls.
          </p>
        </section>
      </main>

      <footer className="footer">
        <p>
          Live SignalForge stack: yfinance prices, Alpha Vantage headlines +
          sentiment, and an XGBoost 48-hour Up / Flat / Down classifier.
        </p>
      </footer>
    </div>
  )
}
