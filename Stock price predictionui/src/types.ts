export interface Stock {
  symbol: string
  name: string
  exchange: string
}

export interface PricePoint {
  date: string
  close: number
  open: number
  high: number
  low: number
  volume: number
}

export interface StockQuote {
  symbol: string
  name: string
  latestPrice: number
  change: number
  changePercent: number
  high14d: number
  low14d: number
  avgVolume: number
  history: PricePoint[]
}

export interface PredictionResult {
  ticker: string
  as_of: string
  horizon: string
  prediction: 0 | 1 | 2
  direction: 'up' | 'down' | 'flat'
  label: 'UP' | 'DOWN' | 'FLAT'
  confidence: number
  probabilities: {
    down: number
    flat: number
    up: number
  }
  latest_close: number
}

export interface NewsHeadline {
  title: string
  url: string
  source: string
  publishedAt: string
  score: number
}

export interface SentimentDay {
  date: string
  avg_sentiment_vader: number
  avg_sentiment_FinBert: number
  sentiment_std: number
  positive_ratio: number
  negative_ratio: number
  article_count: number
  ticker?: string
}

export interface SentimentSummary {
  ticker: string
  start_date: string
  end_date: string
  label: 'Bullish' | 'Bearish' | 'Neutral' | string
  aggregate_score: number
  headlines: NewsHeadline[]
  days: SentimentDay[]
  error?: string
  warning?: string
}

export interface PredictionHistoryRow {
  timestamp: string
  ticker: string
  prediction: 'UP' | 'DOWN' | 'FLAT' | string
  probability: number
  actual_outcome: 'UP' | 'DOWN' | 'FLAT' | string
  correct: boolean
  market_regime: string
  sentiment: string
}

export interface PredictionHistoryResponse {
  title: string
  horizon: string
  note: string
  insight: string
  performance: {
    overall: number
    by_ticker: Record<string, number>
    by_regime: Record<string, number>
  }
  predictions: PredictionHistoryRow[]
}
