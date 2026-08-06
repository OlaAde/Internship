import {
  Area,
  AreaChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import type { PricePoint } from '../types'

interface PriceChartProps {
  data: PricePoint[]
  isPositive: boolean
}

function formatUsd(value: number) {
  return `$${value.toFixed(2)}`
}

function formatVolume(value: number) {
  if (value >= 1_000_000_000) return `${(value / 1_000_000_000).toFixed(1)}B`
  if (value >= 1_000_000) return `${(value / 1_000_000).toFixed(1)}M`
  if (value >= 1_000) return `${(value / 1_000).toFixed(1)}K`
  return String(value)
}

export function PriceChart({ data, isPositive }: PriceChartProps) {
  const stroke = isPositive ? '#1A9E6A' : '#C45C4A'
  const fillId = isPositive ? 'fillUp' : 'fillDown'

  return (
    <ResponsiveContainer width="100%" height="100%">
      <AreaChart data={data} margin={{ top: 12, right: 8, left: 0, bottom: 0 }}>
        <defs>
          <linearGradient id="fillUp" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#1A9E6A" stopOpacity={0.28} />
            <stop offset="100%" stopColor="#1A9E6A" stopOpacity={0} />
          </linearGradient>
          <linearGradient id="fillDown" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#C45C4A" stopOpacity={0.28} />
            <stop offset="100%" stopColor="#C45C4A" stopOpacity={0} />
          </linearGradient>
        </defs>
        <CartesianGrid stroke="rgba(15, 40, 32, 0.08)" vertical={false} />
        <XAxis
          dataKey="date"
          axisLine={false}
          tickLine={false}
          tick={{ fill: '#5A6B64', fontSize: 12, fontFamily: 'Arial, Helvetica, sans-serif' }}
          dy={8}
          interval="preserveStartEnd"
        />
        <YAxis
          domain={['auto', 'auto']}
          axisLine={false}
          tickLine={false}
          tick={{ fill: '#5A6B64', fontSize: 12, fontFamily: 'Arial, Helvetica, sans-serif' }}
          tickFormatter={(v: number) => `$${v}`}
          width={56}
        />
        <Tooltip
          contentStyle={{
            background: '#0F2820',
            border: 'none',
            borderRadius: 8,
            padding: '10px 14px',
            fontFamily: 'Arial, Helvetica, sans-serif',
            boxShadow: '0 8px 24px rgba(15, 40, 32, 0.25)',
          }}
          labelStyle={{ color: '#A8C5B8', marginBottom: 4, fontSize: 12 }}
          itemStyle={{ color: '#F4F7F5', fontSize: 13, padding: 0 }}
          formatter={(value: number, name: string) => {
            if (name === 'volume') return [formatVolume(value), 'Volume']
            return [formatUsd(value), name.charAt(0).toUpperCase() + name.slice(1)]
          }}
        />
        <Area
          type="monotone"
          dataKey="close"
          stroke={stroke}
          strokeWidth={2.25}
          fill={`url(#${fillId})`}
          animationDuration={700}
          animationEasing="ease-out"
          name="close"
        />
      </AreaChart>
    </ResponsiveContainer>
  )
}
