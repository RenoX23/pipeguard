import { useState, useEffect, useRef } from 'react'
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip,
  ReferenceLine, ReferenceArea, ResponsiveContainer
} from 'recharts'
import { STREAMING_DATASETS, DETECTION_THRESHOLD } from '../data/results'

const DATASET_TABS = [
  { key: 'nyc_taxi',    label: 'NYC Taxi',        icon: '🚕' },
  { key: 'credit_card', label: 'Credit Card',     icon: '💳' },
  { key: 'smd',         label: 'Server Machine',  icon: '🖥️' },
  { key: 'uci_census',  label: 'UCI Census',      icon: '📊' },
]

const CustomTooltip = ({ active, payload, label }) => {
  if (!active || !payload?.length) return null
  const d = payload[0]?.payload
  return (
    <div style={{
      background: 'var(--surface-2)', border: '1px solid var(--border-bright)',
      borderRadius: 8, padding: '10px 14px', fontFamily: 'var(--font-mono)', fontSize: 12,
    }}>
      <div style={{ color: 'var(--text-muted)', marginBottom: 6 }}>Batch #{label}</div>
      <div style={{ color: 'var(--accent)', marginBottom: 3 }}>PipeGuard: {d?.pg_score?.toFixed(4)}</div>
      <div style={{
        color: d?.pg_detected ? 'var(--red)' : 'var(--green)', fontSize: 11,
      }}>
        {d?.pg_detected ? '⚡ ANOMALY DETECTED' : '✓ CLEAN'}
      </div>
      {d?.note ? <div style={{ color: 'var(--amber)', fontSize: 10, marginTop: 4 }}>Note: {d.note}</div> : null}
    </div>
  )
}

export default function StreamingChart({ activeDataset = 'nyc_taxi' }) {
  const [selectedKey, setSelectedKey] = useState(activeDataset)
  const [visibleCount, setVisibleCount] = useState(0)
  const [playing, setPlaying] = useState(false)
  const [speed, setSpeed] = useState(120)
  const intervalRef = useRef(null)

  // Sync when parent activeDataset changes
  useEffect(() => {
    setSelectedKey(activeDataset)
    setVisibleCount(0)
    setPlaying(false)
  }, [activeDataset])

  const currentDataset = STREAMING_DATASETS[selectedKey] || STREAMING_DATASETS.nyc_taxi
  const rawData = currentDataset.data || []
  const visibleData = rawData.slice(0, visibleCount)

  const handleTabChange = (key) => {
    setSelectedKey(key)
    setVisibleCount(0)
    setPlaying(false)
  }

  useEffect(() => {
    if (playing) {
      intervalRef.current = setInterval(() => {
        setVisibleCount(c => {
          if (c >= rawData.length) { setPlaying(false); return c }
          return c + 1
        })
      }, speed)
    }
    return () => clearInterval(intervalRef.current)
  }, [playing, speed, rawData.length])

  const reset = () => { setPlaying(false); setVisibleCount(0) }
  const step  = () => setVisibleCount(c => Math.min(c + 1, rawData.length))

  const tp = visibleData.filter(d => d.is_anomalous && d.pg_detected).length
  const fp = visibleData.filter(d => !d.is_anomalous && d.pg_detected).length
  const fn = visibleData.filter(d => d.is_anomalous && !d.pg_detected).length
  const tn = visibleData.filter(d => !d.is_anomalous && !d.pg_detected).length
  const dr = tp + fn > 0 ? (tp / (tp + fn) * 100).toFixed(0) : 0

  const [x1, x2] = currentDataset.anomalyWindow || [24, 34]

  return (
    <div className="container">
      <div className="section-label">Step 3 — Streaming Simulation</div>
      
      {/* Title & Dataset Tabs */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 16, marginBottom: 8 }}>
        <div>
          <h2 className="section-title" style={{ marginBottom: 4 }}>{currentDataset.title}</h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 14 }}>
            Streaming simulation across 40 batches (10–49). Injected anomaly: <span style={{ color: 'var(--red)', fontWeight: 600 }}>{currentDataset.anomalyDesc}</span>.
          </p>
        </div>

        {/* Dataset Tabs */}
        <div style={{ display: 'flex', gap: 6, background: 'var(--surface)', padding: 4, borderRadius: 8, border: '1px solid var(--border)' }}>
          {DATASET_TABS.map(tab => {
            const isTabActive = selectedKey === tab.key
            return (
              <button
                key={tab.key}
                onClick={() => handleTabChange(tab.key)}
                style={{
                  all: 'unset', cursor: 'pointer', padding: '6px 14px', borderRadius: 6,
                  fontSize: 12, fontWeight: 600, fontFamily: 'var(--font-mono)',
                  background: isTabActive ? 'var(--surface-3)' : 'transparent',
                  color: isTabActive ? 'var(--accent)' : 'var(--text-muted)',
                  border: isTabActive ? '1px solid var(--border-bright)' : '1px solid transparent',
                  boxShadow: isTabActive ? '0 0 14px rgba(56,189,248,0.18)' : 'none',
                  transition: 'all 0.2s',
                  display: 'flex', alignItems: 'center', gap: 6,
                }}
              >
                <span>{tab.icon}</span>
                <span>{tab.label}</span>
              </button>
            )
          })}
        </div>
      </div>

      <div style={{ color: 'var(--text-muted)', fontSize: 12, marginBottom: 20, fontFamily: 'var(--font-mono)' }}>
        Streaming metric: <span style={{ color: 'var(--accent)' }}>{currentDataset.metric}</span> · Detection threshold: <span style={{ color: 'var(--amber)' }}>{DETECTION_THRESHOLD}</span>
      </div>

      {/* Controls */}
      <div style={{ display: 'flex', gap: 12, marginBottom: 20, alignItems: 'center', flexWrap: 'wrap' }}>
        <button onClick={() => setPlaying(p => !p)} style={{
          all: 'unset', cursor: 'pointer',
          background: playing ? 'var(--amber-bg)' : 'linear-gradient(135deg, var(--accent), #0284c7)',
          color: playing ? 'var(--amber)' : 'white',
          border: playing ? '1px solid var(--amber)' : 'none',
          padding: '9px 22px', borderRadius: 8, fontWeight: 700, fontSize: 13,
          boxShadow: playing ? 'none' : '0 0 20px rgba(56,189,248,0.25)',
          transition: 'all 0.2s',
        }}>
          {playing ? '⏸ Pause' : visibleCount === 0 ? '▶ Simulate Stream' : '▶ Resume'}
        </button>
        <button onClick={step} style={{
          all: 'unset', cursor: 'pointer',
          background: 'var(--surface)', border: '1px solid var(--border)',
          color: 'var(--text-secondary)', padding: '9px 16px', borderRadius: 8, fontSize: 13,
        }}>→ Step</button>
        <button onClick={reset} style={{
          all: 'unset', cursor: 'pointer',
          background: 'var(--surface)', border: '1px solid var(--border)',
          color: 'var(--text-secondary)', padding: '9px 16px', borderRadius: 8, fontSize: 13,
        }}>↺ Reset</button>

        <div style={{ display: 'flex', gap: 6, alignItems: 'center', marginLeft: 'auto' }}>
          <span style={{ fontSize: 12, color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>Rate:</span>
          {[['Fast', 60], ['Normal', 120], ['Slow', 260]].map(([label, ms]) => (
            <button key={label} onClick={() => setSpeed(ms)} style={{
              all: 'unset', cursor: 'pointer', padding: '5px 10px', borderRadius: 6,
              fontSize: 11, fontFamily: 'var(--font-mono)', fontWeight: 600,
              background: speed === ms ? 'var(--surface-3)' : 'var(--surface)',
              border: `1px solid ${speed === ms ? 'var(--border-bright)' : 'var(--border)'}`,
              color: speed === ms ? 'var(--accent)' : 'var(--text-muted)',
            }}>{label}</button>
          ))}
        </div>
      </div>

      <div className="card" style={{ padding: '24px 12px 16px', marginBottom: 20 }}>
        <ResponsiveContainer width="100%" height={320}>
          <LineChart data={visibleData} margin={{ top: 10, right: 24, left: 0, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
            <XAxis dataKey="batch" tick={{ fill: '#4a6a80', fontSize: 11, fontFamily: 'DM Mono' }} />
            <YAxis domain={[0, 0.65]} tick={{ fill: '#4a6a80', fontSize: 11, fontFamily: 'DM Mono' }} />
            <Tooltip content={<CustomTooltip />} />

            <ReferenceArea x1={x1} x2={x2} fill="rgba(248,113,113,0.08)" strokeOpacity={0} />

            <ReferenceLine y={DETECTION_THRESHOLD} stroke="#fbbf24" strokeDasharray="6 3" strokeWidth={1.5}
              label={{ value: `Threshold ${DETECTION_THRESHOLD}`, position: 'insideTopRight', fill: '#fbbf24', fontSize: 10, fontFamily: 'DM Mono' }} />

            <Line
              type="monotone" dataKey="pg_score"
              stroke="#38bdf8" strokeWidth={2.5} dot={false}
              activeDot={{ r: 5, fill: '#38bdf8', stroke: 'var(--bg)', strokeWidth: 2 }}
              isAnimationActive={false}
              name="PipeGuard Score"
            />
          </LineChart>
        </ResponsiveContainer>

        <div style={{ display: 'flex', gap: 20, justifyContent: 'center', marginTop: 8, fontSize: 11, fontFamily: 'var(--font-mono)', color: 'var(--text-muted)' }}>
          <span><span style={{ color: '#38bdf8' }}>━━</span> PipeGuard Composite Score</span>
          <span><span style={{ color: '#fbbf24' }}>- - -</span> Detection Boundary ({DETECTION_THRESHOLD})</span>
          <span><span style={{ color: '#f87171' }}>▓▓</span> Injected Anomaly Window (Batches {x1}–{x2})</span>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(6, 1fr)', gap: 12 }}>
        {[
          { label: 'Batches Processed', val: visibleCount, color: 'var(--accent)' },
          { label: 'True Positives',    val: tp,           color: 'var(--green)' },
          { label: 'True Negatives',    val: tn,           color: 'var(--green)' },
          { label: 'False Positives',   val: fp,           color: 'var(--red)' },
          { label: 'False Negatives',   val: fn,           color: 'var(--red)' },
          { label: 'Detection Rate',    val: `${dr}%`,     color: 'var(--amber)' },
        ].map(({ label, val, color }) => (
          <div key={label} className="card" style={{ textAlign: 'center', padding: '16px 8px' }}>
            <div style={{ fontFamily: 'var(--font-mono)', fontSize: 26, fontWeight: 500, color }}>{val}</div>
            <div style={{ fontSize: 10, color: 'var(--text-muted)', marginTop: 4, letterSpacing: '0.06em', textTransform: 'uppercase' }}>{label}</div>
          </div>
        ))}
      </div>
    </div>
  )
}
