import type { PredictionResult } from '../types'

interface PredictionPanelProps {
  prediction: PredictionResult | null
  loading: boolean
  error: string | null
}

function formatPct(value: number) {
  return `${(value * 100).toFixed(1)}%`
}

const COPY: Record<
  PredictionResult['direction'],
  { title: string; glyph: string; className: string }
> = {
  up: { title: 'UP', glyph: '▲', className: 'bullish' },
  down: { title: 'DOWN', glyph: '▼', className: 'bearish' },
  flat: { title: 'FLAT', glyph: '◆', className: 'neutral' },
}

export function PredictionPanel({
  prediction,
  loading,
  error,
}: PredictionPanelProps) {
  if (loading && !prediction) {
    return (
      <div className="insight-card">
        <h3 className="insight-title">48-hour signal</h3>
        <p className="insight-empty">
          <span className="spinner" aria-hidden />
          Running XGBoost model…
        </p>
      </div>
    )
  }

  if (error && !prediction) {
    return (
      <div className="insight-card">
        <h3 className="insight-title">48-hour signal</h3>
        <p className="insight-empty error">{error}</p>
      </div>
    )
  }

  if (!prediction) return null

  const meta = COPY[prediction.direction]

  return (
    <div className={`insight-card prediction ${meta.className}`}>
      <div className="insight-header">
        <h3 className="insight-title">48-hour signal</h3>
        <span className="insight-asof">as of {prediction.as_of}</span>
      </div>
      <p className={`prediction-direction ${prediction.direction}`}>
        <span aria-hidden>{meta.glyph}</span> {meta.title}
      </p>
      <p className="prediction-detail">
        {formatPct(prediction.confidence)} confidence
        <span className="prediction-threshold"> · next ~48 hours</span>
      </p>
      <div
        className="confidence-meter"
        role="meter"
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={Math.round(prediction.confidence * 100)}
        aria-label="Prediction confidence"
      >
        <div
          className="confidence-fill"
          style={{ width: `${Math.max(8, prediction.confidence * 100)}%` }}
        />
      </div>
      <dl className="probability-breakdown">
        <div>
          <dt>Up</dt>
          <dd>{formatPct(prediction.probabilities.up)}</dd>
        </div>
        <div>
          <dt>Flat</dt>
          <dd>{formatPct(prediction.probabilities.flat)}</dd>
        </div>
        <div>
          <dt>Down</dt>
          <dd>{formatPct(prediction.probabilities.down)}</dd>
        </div>
      </dl>
    </div>
  )
}
