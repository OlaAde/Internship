import type { SentimentSummary } from '../types'

interface SentimentPanelProps {
  sentiment: SentimentSummary | null
  loading: boolean
  error: string | null
}

function clampScore(value: number) {
  if (Number.isNaN(value)) return 0
  return Math.max(-1, Math.min(1, value))
}

export function SentimentPanel({
  sentiment,
  loading,
  error,
}: SentimentPanelProps) {
  if (loading && !sentiment) {
    return (
      <div className="insight-card sentiment-wide">
        <h3 className="insight-title">News sentiment</h3>
        <p className="insight-empty">
          <span className="spinner" aria-hidden />
          Scoring latest headlines…
        </p>
      </div>
    )
  }

  if ((error || sentiment?.error) && !sentiment?.headlines?.length) {
    return (
      <div className="insight-card sentiment-wide">
        <h3 className="insight-title">News sentiment</h3>
        <p className="insight-empty error">
          {sentiment?.error || error || 'Sentiment unavailable'}
        </p>
      </div>
    )
  }

  if (!sentiment) return null

  const label = sentiment.label || 'Neutral'
  const toneClass =
    label === 'Bullish' ? 'up' : label === 'Bearish' ? 'down' : 'neutral'
  const headlines = sentiment.headlines?.slice(0, 10) ?? []

  return (
    <div className="insight-card sentiment sentiment-wide">
      <div className="insight-header">
        <h3 className="insight-title">News sentiment</h3>
        <span className="insight-asof">latest {headlines.length} headlines</span>
      </div>

      {sentiment.warning && (
        <p className="sentiment-warning">{sentiment.warning}</p>
      )}

      <p className={`sentiment-tone ${toneClass}`}>
        {label}
        <span className="sentiment-score">
          {' '}
          · score {clampScore(sentiment.aggregate_score).toFixed(2)}
        </span>
      </p>

      {headlines.length === 0 ? (
        <p className="insight-empty">No recent headlines found.</p>
      ) : (
        <ol className="headline-list">
          {headlines.map((item, index) => (
            <li key={`${item.publishedAt}-${index}`}>
              {item.url ? (
                <a href={item.url} target="_blank" rel="noreferrer">
                  {item.title || 'Untitled headline'}
                </a>
              ) : (
                <span>{item.title || 'Untitled headline'}</span>
              )}
              <span className="headline-meta">
                {item.publishedAt}
                {item.source ? ` · ${item.source}` : ''}
                {' · '}
                {item.score >= 0 ? '+' : ''}
                {item.score.toFixed(2)}
              </span>
            </li>
          ))}
        </ol>
      )}
    </div>
  )
}
