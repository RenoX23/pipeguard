import { useState, useEffect, useRef } from 'react'
import { DATASETS, DETECTION_THRESHOLD } from '../data/results'

function ScoreBar({ value, color, delay = 0, animate }) {
  const pct = Math.min(100, Math.round(value * 100))
  return (
    <div className="score-bar-track" style={{ marginTop: 6 }}>
      <div className="score-bar-fill" style={{
        width: animate ? `${pct}%` : '0%',
        background: color,
        transition: `width 0.8s cubic-bezier(.16,1,.3,1) ${delay}ms`,
      }} />
    </div>
  )
}

function StageCard({ title, color, icon, children, visible }) {
  return (
    <div className="card" style={{
      border: `1px solid ${visible ? color + '55' : 'var(--border)'}`,
      boxShadow: visible ? `0 0 24px ${color}22` : 'none',
      transition: 'all 0.5s ease',
      opacity: visible ? 1 : 0.35,
      minHeight: 330,
      display: 'flex', flexDirection: 'column',
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 16 }}>
        <div style={{
          width: 32, height: 32, borderRadius: 8,
          background: `${color}22`, border: `1px solid ${color}55`,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontSize: 14,
        }}>{icon}</div>
        <div style={{ fontWeight: 700, fontSize: 14 }}>{title}</div>
      </div>
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
        {children}
      </div>
    </div>
  )
}

function TierBadge({ tier }) {
  const map = {
    clean:     { label: 'CLEAN → Silver Table', cls: 'badge-green', icon: '✓' },
    review:    { label: 'REVIEW → DLQ Review',   cls: 'badge-amber', icon: '⚑' },
    high_risk: { label: 'HIGH RISK → DLQ Alert',  cls: 'badge-red',   icon: '✕' },
  }
  const t = map[tier] || map.clean
  return <span className={`badge ${t.cls}`} style={{ fontSize: 13, padding: '6px 14px' }}>{t.icon} {t.label}</span>
}

function Arrow({ active }) {
  return (
    <div style={{
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      color: active ? 'var(--accent)' : 'var(--text-muted)',
      fontSize: 22, transition: 'color 0.4s',
      animation: active ? 'flowArrow 1.2s ease-in-out infinite' : 'none',
    }}>→</div>
  )
}

const STEPS = ['idle', 'ingesting', 'stage1', 'stage1_done', 'stage2', 'stage2_done', 'routing', 'done']

export default function PipelineSimulator({ datasetKey }) {
  const ds = DATASETS[datasetKey]
  const [step, setStep]           = useState('idle')
  const [batchType, setBatchType] = useState('anomalous')
  const [animate, setAnimate]     = useState(false)
  const timer = useRef(null)

  const scores = batchType === 'anomalous' ? ds.stage2 : {
    if_score: ds.stage2.if_score * 0.4,
    ks_psi_score: ds.stage2.ks_psi_score * 0.3,
    adwin_score: 0,
    composite: ds.pg_score_clean,
  }
  const structural = batchType === 'anomalous' ? ds.stage1.structural_score : 0

  const tier =
    scores.composite >= 0.70 ? 'high_risk' :
    scores.composite >= 0.40 ? 'review' : 'clean'

  const run = () => {
    setAnimate(false)
    setStep('ingesting')
    const seq = [
      [700,  () => setStep('stage1')],
      [1500, () => { setStep('stage1_done'); setAnimate(true) }],
      [2700, () => setStep('stage2')],
      [3900, () => setStep('stage2_done')],
      [5100, () => setStep('routing')],
      [6100, () => setStep('done')],
    ]
    seq.forEach(([ms, fn]) => { timer.current = setTimeout(fn, ms) })
  }

  useEffect(() => () => clearTimeout(timer.current), [])

  const isAfter = (s) => {
    const idx = STEPS.indexOf(step)
    return idx >= STEPS.indexOf(s)
  }

  return (
    <div className="container">
      {/* Header */}
      <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', marginBottom: 28 }}>
        <div>
          <div className="section-label">Step 2 — Pipeline Simulation</div>
          <h2 className="section-title">Live Batch Flow & Scoring</h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: 14, marginTop: 4 }}>
            Watch incoming batches propagate through Stage 1 (structural), Stage 2 (semantic ensemble), and into DLQ quarantine.
          </p>
        </div>

        {/* Controls */}
        <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
          <div style={{ display: 'flex', gap: 4, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 8, padding: 4 }}>
            {['clean', 'anomalous'].map(t => (
              <button key={t} onClick={() => { setBatchType(t); setStep('idle'); setAnimate(false) }} style={{
                all: 'unset', cursor: 'pointer', padding: '6px 14px', borderRadius: 6,
                fontSize: 12, fontWeight: 600, fontFamily: 'var(--font-mono)',
                background: batchType === t ? 'var(--surface-3)' : 'transparent',
                color: batchType === t
                  ? (t === 'anomalous' ? 'var(--red)' : 'var(--green)')
                  : 'var(--text-muted)',
                transition: 'all 0.2s',
              }}>
                {t === 'clean' ? '✓ Clean Batch' : '⚡ Anomalous Batch'}
              </button>
            ))}
          </div>

          <button onClick={run} style={{
            all: 'unset', cursor: 'pointer',
            background: 'linear-gradient(135deg, var(--accent), #0284c7)',
            color: 'white', padding: '10px 24px', borderRadius: 8,
            fontWeight: 700, fontSize: 13, letterSpacing: '0.04em',
            boxShadow: '0 0 20px rgba(56,189,248,0.3)',
            transition: 'all 0.2s',
          }}>▶ Run Pipeline</button>
        </div>
      </div>

      {/* Pipeline flow */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 32px 1fr 32px 1fr 32px 1fr', gap: 0, alignItems: 'center' }}>

        {/* DATA SOURCE */}
        <StageCard title={ds.label} color="#64748b" icon={ds.icon} visible>
          <div style={{ fontSize: 12, color: 'var(--text-secondary)', lineHeight: 1.9, fontFamily: 'var(--font-mono)' }}>
            <div><span style={{ color: 'var(--text-muted)' }}>Total rows: </span>{ds.rows}</div>
            <div><span style={{ color: 'var(--text-muted)' }}>Schema:     </span>{ds.columns} columns</div>
            <div><span style={{ color: 'var(--text-muted)' }}>Reference:  </span>{ds.ref_rows.toLocaleString()} rows</div>
            <div><span style={{ color: 'var(--text-muted)' }}>Batch size: </span>5,000 rows</div>
          </div>
          {isAfter('ingesting') && (
            <div className="badge badge-blue" style={{ marginTop: 14, fontSize: 11, alignSelf: 'flex-start' }}>
              <span className="pulse-dot" style={{ color: 'var(--accent)' }} /> Streaming batch...
            </div>
          )}
        </StageCard>

        <Arrow active={isAfter('ingesting')} />

        {/* STAGE 1 */}
        <StageCard title="Stage 1 · Structural" color="#a78bfa" icon="⚙️" visible={isAfter('stage1')}>
          {isAfter('stage1') ? (
            <>
              <div style={{ fontSize: 11, color: 'var(--text-secondary)', marginBottom: 8, fontFamily: 'var(--font-mono)' }}>
                Auto-schema (mean + 2σ):
              </div>
              {[
                { label: 'Null Rate Check', val: structural > 0 ? 'VIOLATION' : 'PASS', ok: structural === 0 },
                { label: 'Schema Drift',    val: ds.stage1.schema_violations > 0 ? 'DRIFT' : 'STABLE', ok: ds.stage1.schema_violations === 0 },
                { label: 'Format Pattern',  val: ds.stage1.format_violations > 0 ? 'VIOLATION' : 'PASS', ok: ds.stage1.format_violations === 0 },
              ].map(({ label, val, ok }) => (
                <div key={label} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '4px 0', borderBottom: '1px solid var(--border)' }}>
                  <span style={{ fontSize: 11, color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)' }}>{label}</span>
                  <span style={{ fontSize: 10, color: ok ? 'var(--green)' : 'var(--red)', fontWeight: 700, fontFamily: 'var(--font-mono)' }}>{val}</span>
                </div>
              ))}
              {isAfter('stage1_done') && (
                <div style={{ marginTop: 12 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 2 }}>
                    <span style={{ fontSize: 11, color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)' }}>Structural Score</span>
                    <span style={{ fontSize: 12, color: '#a78bfa', fontWeight: 700, fontFamily: 'var(--font-mono)' }}>{structural.toFixed(4)}</span>
                  </div>
                  <ScoreBar value={structural} color="#a78bfa" animate={animate} />
                  <div style={{ fontSize: 10, color: 'var(--text-muted)', marginTop: 4, fontFamily: 'var(--font-mono)' }}>
                    Weight 0.35 · XCom broadcast →
                  </div>
                </div>
              )}
            </>
          ) : (
            <div style={{ color: 'var(--text-muted)', fontSize: 12, fontFamily: 'var(--font-mono)', textAlign: 'center' }}>Waiting for batch…</div>
          )}
        </StageCard>

        <Arrow active={isAfter('stage2')} />

        {/* STAGE 2 */}
        <StageCard title="Stage 2 · Semantic ML" color="#38bdf8" icon="🧠" visible={isAfter('stage2')}>
          {isAfter('stage2') ? (
            <>
              {[
                { label: 'Isolation Forest', weight: 0.35, val: scores.if_score,      color: '#38bdf8' },
                { label: 'KS-PSI (drift)',   weight: 0.20, val: scores.ks_psi_score,  color: '#818cf8' },
                { label: 'ADWIN (streaming)', weight: 0.10, val: scores.adwin_score,  color: '#34d399' },
                { label: 'Stage 1 XCom',     weight: 0.35, val: structural,            color: '#a78bfa' },
              ].map(({ label, weight, val, color }) => (
                <div key={label} style={{ marginBottom: 6 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ fontSize: 10, color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)' }}>
                      {label} <span style={{ color: 'var(--text-muted)' }}>×{weight}</span>
                    </span>
                    <span style={{ fontSize: 11, color, fontWeight: 700, fontFamily: 'var(--font-mono)' }}>{val.toFixed(4)}</span>
                  </div>
                  <ScoreBar value={val} color={color} animate={isAfter('stage2_done')} />
                </div>
              ))}

              {isAfter('stage2_done') && (
                <div style={{
                  marginTop: 10, padding: '8px 10px', borderRadius: 8,
                  background: 'var(--accent-dim)', border: '1px solid var(--border-bright)',
                }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: 11, color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)' }}>Composite</span>
                    <span style={{ fontSize: 16, color: 'var(--accent)', fontWeight: 700, fontFamily: 'var(--font-mono)' }}>
                      {scores.composite.toFixed(4)}
                    </span>
                  </div>
                  <div style={{ fontSize: 10, color: scores.composite >= DETECTION_THRESHOLD ? 'var(--red)' : 'var(--green)', marginTop: 2, fontFamily: 'var(--font-mono)' }}>
                    Threshold {DETECTION_THRESHOLD} · {scores.composite >= DETECTION_THRESHOLD ? '⚡ ANOMALOUS' : '✓ CLEAN'}
                  </div>
                </div>
              )}
            </>
          ) : (
            <div style={{ color: 'var(--text-muted)', fontSize: 12, fontFamily: 'var(--font-mono)', textAlign: 'center' }}>Awaiting Stage 1…</div>
          )}
        </StageCard>

        <Arrow active={isAfter('routing')} />

        {/* DLQ ROUTING */}
        <StageCard title="Quarantine (DLQ)" color={tier === 'high_risk' ? '#ef4444' : tier === 'review' ? '#fbbf24' : '#34d399'} icon="📬" visible={isAfter('routing')}>
          {isAfter('routing') ? (
            <div style={{ textAlign: 'center', padding: '12px 0' }}>
              <div style={{ fontSize: 32, marginBottom: 8 }}>
                {tier === 'high_risk' ? '🔴' : tier === 'review' ? '🟠' : '🟢'}
              </div>
              <TierBadge tier={tier} />
              <div style={{ marginTop: 14, fontSize: 11, color: 'var(--text-secondary)', lineHeight: 1.7, fontFamily: 'var(--font-mono)' }}>
                {tier === 'high_risk' && <>Score ≥ 0.70<br />dlq.high_risk table<br />Urgent Alert Pushed</>}
                {tier === 'review'    && <>0.40 ≤ Score &lt; 0.70<br />dlq.review table<br />Manual Review Triggered</>}
                {tier === 'clean'     && <>Score &lt; 0.40<br />silver.clean_records<br />Pipeline Cleared</>}
              </div>
              <div style={{ marginTop: 12, fontSize: 10, color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
                PostgreSQL persistence<br />dbt materialization
              </div>
            </div>
          ) : (
            <div style={{ color: 'var(--text-muted)', fontSize: 12, fontFamily: 'var(--font-mono)', textAlign: 'center' }}>Awaiting score…</div>
          )}
        </StageCard>
      </div>

      {/* Status bar narration */}
      <div style={{ marginTop: 24, padding: '12px 18px', background: 'var(--surface)', borderRadius: 8, border: '1px solid var(--border)', display: 'flex', alignItems: 'center', gap: 12 }}>
        <div className="pulse-dot" style={{ color: step === 'idle' ? 'var(--text-muted)' : step === 'done' ? 'var(--green)' : 'var(--accent)', flexShrink: 0 }} />
        <span style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--text-secondary)' }}>
          {step === 'idle'       && 'Select batch type and click Run Pipeline to begin simulation.'}
          {step === 'ingesting'  && `Ingesting ${batchType} batch from ${ds.label}…`}
          {step === 'stage1'     && 'Stage 1: Running structural checks — auto-schema inference, null rate, format validation…'}
          {step === 'stage1_done'&& `Stage 1 complete. Structural score: ${structural.toFixed(4)}. Forwarding via XCom to Stage 2…`}
          {step === 'stage2'     && 'Stage 2: Running Isolation Forest, KS-PSI, and ADWIN detectors…'}
          {step === 'stage2_done'&& `Stage 2 complete. Composite score: ${scores.composite.toFixed(4)}. Applying DLQ routing logic…`}
          {step === 'routing'    && `Routing batch to ${tier.replace('_',' ').toUpperCase()}. Writing to PostgreSQL…`}
          {step === 'done'       && `✓ Pipeline complete. Batch classified as ${tier.replace('_',' ').toUpperCase()}. dbt will materialize scores into monitoring schema.`}
        </span>
      </div>
    </div>
  )
}
