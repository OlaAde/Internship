import { WATCHLIST } from '../data/watchlist'

interface TickerSelectorProps {
  value: string
  onChange: (symbol: string) => void
  disabled?: boolean
}

export function TickerSelector({ value, onChange, disabled }: TickerSelectorProps) {
  return (
    <div className="ticker-selector">
      <label htmlFor="ticker" className="ticker-label">
        Symbol
      </label>
      <div className="ticker-control">
        <select
          id="ticker"
          value={value}
          disabled={disabled}
          onChange={(e) => onChange(e.target.value)}
          aria-label="Select stock symbol"
        >
          {WATCHLIST.map((stock) => (
            <option key={stock.symbol} value={stock.symbol}>
              {stock.symbol} — {stock.name}
            </option>
          ))}
        </select>
        <span className="ticker-chevron" aria-hidden>
          <svg width="14" height="14" viewBox="0 0 14 14" fill="none">
            <path
              d="M3 5L7 9L11 5"
              stroke="currentColor"
              strokeWidth="1.75"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        </span>
      </div>
      <p className="ticker-hint">10 high-volume names · API-safe watchlist</p>
    </div>
  )
}
