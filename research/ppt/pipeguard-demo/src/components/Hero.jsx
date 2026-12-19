import { useEffect, useState } from 'react'

const STATS = [
  { value: '4',    label: 'Datasets Evaluated', suffix: '' },
  { value: '100',  label: 'Detection Rate',      suffix: '%' },
  { value: '0',    label: 'False Positives',      suffix: '%' },
  { value: '3',    label: 'ML Detectors',         suffix: '' },
]

function CountUp({ target, suffix, duration = 1400 }) {
  const [val, setVal] = useState(0)
  useEffect(() => {
    const n = parseFloat(target)
    const start = performance.now()
    const tick = (now) => {
      const p = Math.min((now - start) / duration, 1)
      const eased = 1 - Math.pow(1 - p, 3)
      setVal(Math.round(eased * n))
      if (p < 1) requestAnimationFrame(tick)
    }
    requestAnimationFrame(tick)
  }, [target, duration])
  return <>{val}{suffix}</>
}

export default function Hero() {
  const [mounted, setMounted] = useState(false)
  useEffect(() => { setTimeout(() => setMounted(true), 100) }, [])

  return (
    <section id="hero" style={{
      minHeight: '88vh',
      display: 'flex', flexDirection: 'column', justifyContent: 'center',
      padding: '100px 32px 60px',
      maxWidth: 1200, margin: '0 auto',
    }}>
      <div style={{
        opacity: mounted ? 1 : 0, transform: mounted ? 'translateY(0)' : 'translateY(20px)',
        transition: 'all 0.6s ease 0.1s',
      }}>
        <div className="section-label">M.Tech Dissertation · Second Review · 2026</div>
      </div>

      <div style={{
        opacity: mounted ? 1 : 0, transform: mounted ? 'translateY(0)' : 'translateY(30px)',
        transition: 'all 0.7s ease 0.25s',
        marginTop: 20,
      }}>
        <h1 style={{
          fontFamily: 'var(--font-display)',
          fontSize: 'clamp(36px, 6vw, 68px)',
          fontWeight: 800,
          lineHeight: 1.05,
          letterSpacing: '-0.03em',
          maxWidth: 900,
        }}>
          <span style={{ color: 'var(--text-primary)' }}>PipeGuard</span>
          <br />
          <span style={{
            background: 'linear-gradient(90deg, var(--accent) 0%, #818cf8 100%)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor: 'transparent',
          }}>
            Dual-Stage ETL
          </span>
          <br />
          <span style={{ color: 'var(--text-secondary)', fontSize: '0.7em', fontWeight: 600 }}>
            Data Quality Intelligence
          </span>
        </h1>
      </div>

      <div style={{
        opacity: mounted ? 1 : 0, transform: mounted ? 'translateY(0)' : 'translateY(20px)',
        transition: 'all 0.7s ease 0.4s',
        marginTop: 24, maxWidth: 650,
      }}>
        <p style={{ color: 'var(--text-secondary)', fontSize: 16, lineHeight: 1.65 }}>
          An unsupervised ML framework that automatically detects structural and semantic
          anomalies in cloud-native ETL pipelines — and quarantines them before they corrupt
          downstream analytics.
        </p>
      </div>

      <div style={{
        opacity: mounted ? 1 : 0, transform: mounted ? 'translateY(0)' : 'translateY(20px)',
        transition: 'all 0.7s ease 0.55s',
        marginTop: 28,
      }}>
        <div style={{
          display: 'inline-block',
          background: 'var(--accent-dim)',
          border: '1px solid var(--border-bright)',
          borderRadius: 10, padding: '12px 20px',
          fontFamily: 'var(--font-mono)', fontSize: 13,
        }}>
          <span style={{ color: 'var(--text-muted)' }}>Objective 2 Focus — </span>
          <span style={{ color: 'var(--accent)' }}>
            Design and implement PipeGuard, a dual-stage ML-based framework
            for automated detection of data-quality anomalies in cloud-native ETL pipelines.
          </span>
        </div>
      </div>

      <div style={{
        opacity: mounted ? 1 : 0, transform: mounted ? 'translateY(0)' : 'translateY(20px)',
        transition: 'all 0.7s ease 0.7s',
        display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)',
        gap: 16, marginTop: 44,
      }}>
        {STATS.map((s, i) => (
          <div key={i} className="card" style={{ textAlign: 'center', padding: '24px 16px' }}>
            <div style={{
              fontFamily: 'var(--font-mono)',
              fontSize: 38, fontWeight: 500,
              color: 'var(--accent)', lineHeight: 1,
            }}>
              {mounted && <CountUp target={s.value} suffix={s.suffix} duration={1200 + i * 200} />}
            </div>
            <div style={{ fontSize: 11, color: 'var(--text-muted)', marginTop: 8, fontWeight: 500, letterSpacing: '0.06em', textTransform: 'uppercase' }}>
              {s.label}
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
