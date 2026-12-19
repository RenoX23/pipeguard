import { ABLATION_SUMMARY } from '../data/results'

export default function AblationPanel() {
  return (
    <div className="container">
      <div className="section-label">Step 5 — Architectural Ablation</div>
      <h2 className="section-title" style={{ marginBottom: 8 }}>Component Ablation Study</h2>
      <p style={{ color: 'var(--text-secondary)', fontSize: 14, marginBottom: 28 }}>
        Systematic removal of each detector configuration across 60 evaluation runs (5 configs × 4 datasets × 3 seeds).
      </p>

      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontFamily: 'var(--font-mono)', fontSize: 12 }}>
          <thead>
            <tr style={{ background: 'var(--surface-2)', borderBottom: '1px solid var(--border)' }}>
              <th style={{ padding: '14px 20px', color: 'var(--text-secondary)', fontWeight: 600 }}>Configuration</th>
              <th style={{ padding: '14px 20px', color: 'var(--text-secondary)', fontWeight: 600 }}>Null Spike DR</th>
              <th style={{ padding: '14px 20px', color: 'var(--text-secondary)', fontWeight: 600 }}>Dist. Shift DR</th>
              <th style={{ padding: '14px 20px', color: 'var(--text-secondary)', fontWeight: 600 }}>Mixed Anomaly DR</th>
              <th style={{ padding: '14px 20px', color: 'var(--text-secondary)', fontWeight: 600 }}>False Alarm Rate (FPR)</th>
            </tr>
          </thead>
          <tbody>
            {ABLATION_SUMMARY.map((row, i) => {
              const isFull = row.config === 'Full PipeGuard'
              return (
                <tr key={row.config} style={{
                  borderBottom: i < ABLATION_SUMMARY.length - 1 ? '1px solid var(--border)' : 'none',
                  background: isFull ? 'var(--accent-dim)' : 'transparent',
                  fontWeight: isFull ? 700 : 400,
                }}>
                  <td style={{ padding: '14px 20px', color: isFull ? 'var(--accent)' : 'var(--text-primary)' }}>
                    {isFull ? '★ ' : ''}{row.config}
                  </td>
                  <td style={{ padding: '14px 20px', color: row.null_dr === 1 ? 'var(--green)' : 'var(--amber)' }}>
                    {(row.null_dr * 100).toFixed(0)}%
                  </td>
                  <td style={{ padding: '14px 20px', color: row.shift_dr > 0.5 ? 'var(--green)' : row.shift_dr > 0 ? 'var(--amber)' : 'var(--red)' }}>
                    {(row.shift_dr * 100).toFixed(0)}%
                  </td>
                  <td style={{ padding: '14px 20px', color: row.mixed_dr === 1 ? 'var(--green)' : 'var(--amber)' }}>
                    {(row.mixed_dr * 100).toFixed(0)}%
                  </td>
                  <td style={{ padding: '14px 20px', color: row.fpr === 0 ? 'var(--green)' : 'var(--red)' }}>
                    {(row.fpr * 100).toFixed(0)}%
                  </td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>

      <div style={{ marginTop: 20, display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 16 }}>
        <div className="card" style={{ padding: 16 }}>
          <div style={{ fontSize: 11, fontFamily: 'var(--font-mono)', color: 'var(--accent)', marginBottom: 4 }}>FINDING 1</div>
          <div style={{ fontWeight: 700, fontSize: 13, marginBottom: 4 }}>Stage 1 Misses Distribution Shifts</div>
          <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
            Structural checks alone achieve 100% on nulls, but 0% on numerical distribution drift without statistical ML detectors.
          </div>
        </div>
        <div className="card" style={{ padding: 16 }}>
          <div style={{ fontSize: 11, fontFamily: 'var(--font-mono)', color: 'var(--accent)', marginBottom: 4 }}>FINDING 2</div>
          <div style={{ fontWeight: 700, fontSize: 13, marginBottom: 4 }}>Isolation Forest Alone Is Insufficient</div>
          <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
            IF alone achieves only 25% on null spikes and suffers from higher false alarm rates (25% on SMD) when unconstrained.
          </div>
        </div>
        <div className="card" style={{ padding: 16 }}>
          <div style={{ fontSize: 11, fontFamily: 'var(--font-mono)', color: 'var(--accent)', marginBottom: 4 }}>FINDING 3</div>
          <div style={{ fontWeight: 700, fontSize: 13, marginBottom: 4 }}>Dual-Stage Composite Synergy</div>
          <div style={{ fontSize: 12, color: 'var(--text-secondary)' }}>
            Only Full PipeGuard (w: 0.35/0.35/0.20/0.10) achieves robust 100% detection across mixed anomalies with 0% false positives.
          </div>
        </div>
      </div>
    </div>
  )
}
