import type { StockQuote } from '../types'

interface QuoteSummaryProps {
  quote: StockQuote
}

function formatUsd(value: number) {
  return value.toLocaleString('en-US', {
    style: 'currency',
    currency: 'USD',
  })
}

function formatVolume(value: number) {
  if (value >= 1_000_000) return `${(value / 1_000_000).toFixed(1)}M`
  if (value >= 1_000) return `${(value / 1_000).toFixed(1)}K`
  return String(value)
}

export function QuoteSummary({ quote }: QuoteSummaryProps) {
  const isPositive = quote.change >= 0
  const sign = isPositive ? '+' : ''

  return (
    <div className="quote-summary">
      <div className="quote-identity">
        <h2 className="quote-symbol">{quote.symbol}</h2>
        <p className="quote-name">{quote.name}</p>
      </div>
      <div className="quote-price-block">
        <p className="quote-price">{formatUsd(quote.latestPrice)}</p>
        <p className={`quote-change ${isPositive ? 'up' : 'down'}`}>
          {sign}
          {formatUsd(quote.change)} ({sign}
          {quote.changePercent.toFixed(2)}%)
          <span className="quote-period"> · 14d</span>
        </p>
      </div>
      <dl className="quote-stats">
        <div>
          <dt>14d High</dt>
          <dd>{formatUsd(quote.high14d)}</dd>
        </div>
        <div>
          <dt>14d Low</dt>
          <dd>{formatUsd(quote.low14d)}</dd>
        </div>
        <div>
          <dt>Avg Volume</dt>
          <dd>{formatVolume(quote.avgVolume)}</dd>
        </div>
      </dl>
    </div>
  )
}
