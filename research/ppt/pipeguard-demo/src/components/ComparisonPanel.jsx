import { DATASETS } from '../data/results'
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, Legend
} from 'recharts'

export default function ComparisonPanel() {
  const chartData = Object.entries(DATASETS).map(([key, ds]) => ({
    name: ds.label.split(' ')[0],
    fullName: ds.label,
    'PipeGuard DR': ds.pg_dr * 100,
    'Great Expectations DR': ds.ge_dr * 100,
    'PipeGuard FPR': ds.pg_fpr * 100,
    'Great Expectations FPR': ds.ge_fpr * 100,
  }))

  return (
    <div className="container">
      <div className="section-label">Step 4 — Empirical Benchmark</div>
      <h2 className="section-title" style={{ marginBottom: 8 }}>PipeGuard vs Great Expectations</h2>
      <p style={{ color: 'var(--text-secondary)', fontSize: 14, marginBottom: 28 }}>
        Comparison against rule-based industry standard Great Expectations (GE) across all 4 benchmark datasets.
      </p>

      <div style={{ display: 'grid', gridTemplateColumns: '1.2fr 1fr', gap: 24, alignItems: 'stretch' }}>
        <div className="card" style={{ padding: '24px 16px 16px' }}>
          <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 16 }}>Detection Rate (DR) Comparison</div>
          <ResponsiveContainer width="100%" height={260}>
            <BarChart data={chartData} margin={{ top: 10, right: 16, left: -10, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
              <XAxis dataKey="name" tick={{ fill: '#8fb3cc', fontSize: 11, fontFamily: 'DM Mono' }} />
              <YAxis domain={[0, 100]} unit="%" tick={{ fill: '#4a6a80', fontSize: 11, fontFamily: 'DM Mono' }} />
              <Tooltip
                contentStyle={{ background: '#0d1420', border: '1px solid rgba(99,179,237,0.2)', borderRadius: 8, fontFamily: 'DM Mono', fontSize: 11 }}
              />
              <Legend wrapperStyle={{ fontSize: 11, fontFamily: 'DM Mono', paddingTop: 10 }} />
              <Bar dataKey="PipeGuard DR" fill="#38bdf8" radius={[4, 4, 0, 0]} />
              <Bar dataKey="Great Expectations DR" fill="#64748b" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div>
            <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 14 }}>Core Empirical Findings</div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              <div style={{ background: 'var(--surface-2)', padding: '12px 14px', borderRadius: 8, borderLeft: '3px solid var(--accent)' }}>
                <div style={{ fontWeight: 600, fontSize: 13, color: 'var(--text-primary)' }}>Credit Card Fraud: 100% vs 0%</div>
                <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginTop: 4 }}>
                  GE failed completely on distribution shifts because rule-based bounds allow subtle multivariate deviations to slip through. PipeGuard's Isolation Forest detected them instantly.
                </div>
              </div>

              <div style={{ background: 'var(--surface-2)', padding: '12px 14px', borderRadius: 8, borderLeft: '3px solid var(--green)' }}>
                <div style={{ fontWeight: 600, fontSize: 13, color: 'var(--text-primary)' }}>Zero False Alarms (0.00 FPR)</div>
                <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginTop: 4 }}>
                  Across all clean validation batches across 3 seeds each, PipeGuard triggered 0 false alerts, demonstrating strict specificity.
                </div>
              </div>

              <div style={{ background: 'var(--surface-2)', padding: '12px 14px', borderRadius: 8, borderLeft: '3px solid var(--amber)' }}>
                <div style={{ fontWeight: 600, fontSize: 13, color: 'var(--text-primary)' }}>Unsupervised Zero-Config Baseline</div>
                <div style={{ fontSize: 12, color: 'var(--text-secondary)', marginTop: 4 }}>
                  GE required explicit column-by-column expectation authoring. PipeGuard inferred schemas dynamically using mean + 2σ bounds.
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
