import { DATASETS } from '../data/results'

export default function DatasetSelector({ active, onSelect }) {
  const datasets = Object.entries(DATASETS)

  return (
    <div className="container">
      <div className="section-label">Step 1 — Select Dataset</div>
      <h2 className="section-title" style={{ marginBottom: 8 }}>Choose a Data Source</h2>
      <p style={{ color: 'var(--text-secondary)', fontSize: 14, marginBottom: 28 }}>
        PipeGuard was evaluated across 4 real-world datasets. Click to load any dataset into the pipeline engine.
      </p>

      <div style={{
        display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 16,
      }}>
        {datasets.map(([key, ds]) => {
          const isActive = active === key
          return (
            <button key={key} onClick={() => onSelect(key)} style={{
              all: 'unset', cursor: 'pointer',
              background: isActive ? 'var(--surface-2)' : 'var(--surface)',
              border: `1px solid ${isActive ? 'var(--accent)' : 'var(--border)'}`,
              borderRadius: 'var(--r-lg)',
              padding: 20, textAlign: 'left',
              boxShadow: isActive ? '0 0 24px rgba(56,189,248,0.18)' : 'none',
              transition: 'all 0.25s ease',
              position: 'relative', overflow: 'hidden',
            }}>
              {isActive && (
                <div style={{
                  position: 'absolute', top: 0, left: 0, right: 0, height: 3,
                  background: 'linear-gradient(90deg, var(--accent), #818cf8)',
                }} />
              )}

              <div style={{ fontSize: 26, marginBottom: 10 }}>{ds.icon}</div>
              <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 4, color: 'var(--text-primary)' }}>
                {ds.label}
              </div>
              <div style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--accent)', marginBottom: 8 }}>
                {ds.rows} rows · {ds.columns} cols
              </div>
              <div style={{ fontSize: 12, color: 'var(--text-secondary)', lineHeight: 1.5, minHeight: 54 }}>
                {ds.description}
              </div>
              <div style={{ marginTop: 12 }}>
                <span style={{
                  fontSize: 10, fontFamily: 'var(--font-mono)',
                  background: 'var(--red-bg)', color: 'var(--red)',
                  padding: '3px 8px', borderRadius: 4, display: 'inline-block',
                }}>
                  ⚡ {ds.anomaly_type}
                </span>
              </div>

              {isActive && (
                <div style={{
                  position: 'absolute', bottom: 10, right: 12,
                  fontSize: 10, fontFamily: 'var(--font-mono)',
                  color: 'var(--accent)', letterSpacing: '0.1em', fontWeight: 700,
                }}>ACTIVE</div>
              )}
            </button>
          )
        })}
      </div>
    </div>
  )
}
