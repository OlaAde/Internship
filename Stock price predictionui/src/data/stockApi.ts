import type {
  PricePoint,
  PredictionHistoryResponse,
  PredictionResult,
  SentimentSummary,
  StockQuote,
} from '../types'
import { getStockBySymbol } from './watchlist'

const API_BASE = (() => {
  const raw = import.meta.env.VITE_API_BASE_URL
  // Dev default: Vite proxy (/api → backend).
  // Prod Docker: build with VITE_API_BASE_URL= (empty) for same-origin calls.
  if (raw === undefined) return '/api'
  return String(raw).replace(/\/$/, '')
})()

interface BackendBar {
  Date: string
  Open: number
  High: number
  Low: number
  Close: number
  Volume: number
}

function formatShortDate(iso: string): string {
  const d = new Date(`${iso}T00:00:00`)
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
}

function toPricePoints(bars: BackendBar[]): PricePoint[] {
  return bars.map((bar) => ({
    date: formatShortDate(bar.Date),
    open: Number(bar.Open),
    high: Number(bar.High),
    low: Number(bar.Low),
    close: Number(bar.Close),
    volume: Number(bar.Volume),
  }))
}

async function apiGet<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`)
  if (!response.ok) {
    let detail = `Request failed (${response.status})`
    try {
      const body = await response.json()
      if (typeof body?.detail === 'string') detail = body.detail
    } catch {
      // ignore JSON parse errors
    }
    throw new Error(detail)
  }
  return response.json() as Promise<T>
}

export async function fetchStockQuote(symbol: string): Promise<StockQuote> {
  const stock = getStockBySymbol(symbol)
  if (!stock) {
    throw new Error(`Symbol "${symbol}" is not in the allowed watchlist.`)
  }

  const bars = await apiGet<BackendBar[]>(`/stock/${encodeURIComponent(symbol)}`)
  if (!Array.isArray(bars) || bars.length === 0) {
    throw new Error(`No market data returned for ${symbol}.`)
  }

  const window = bars.slice(-14)
  const history = toPricePoints(window)
  const first = history[0]
  const last = history[history.length - 1]
  const change = +(last.close - first.close).toFixed(2)
  const changePercent = +((change / first.close) * 100).toFixed(2)
  const high14d = Math.max(...history.map((p) => p.high))
  const low14d = Math.min(...history.map((p) => p.low))
  const avgVolume = Math.round(
    history.reduce((sum, p) => sum + p.volume, 0) / history.length,
  )

  return {
    symbol: stock.symbol,
    name: stock.name,
    latestPrice: last.close,
    change,
    changePercent,
    high14d,
    low14d,
    avgVolume,
    history,
  }
}

export async function fetchPrediction(symbol: string): Promise<PredictionResult> {
  return apiGet<PredictionResult>(`/predict/${encodeURIComponent(symbol)}`)
}

export async function fetchSentiment(symbol: string): Promise<SentimentSummary> {
  return apiGet<SentimentSummary>(`/news/${encodeURIComponent(symbol)}`)
}

export async function fetchPredictionHistory(): Promise<PredictionHistoryResponse> {
  return apiGet<PredictionHistoryResponse>('/history')
}
