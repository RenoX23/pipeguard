import { useState, useEffect } from 'react'

const sections = ['Overview', 'Datasets', 'Pipeline', 'Streaming', 'Comparison', 'Ablation']
const ids      = ['hero',     'datasets', 'pipeline', 'streaming', 'comparison', 'ablation']

export default function Nav() {
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const fn = () => setScrolled(window.scrollY > 30)
    window.addEventListener('scroll', fn)
    return () => window.removeEventListener('scroll', fn)
  }, [])

  return (
    <nav style={{
      position: 'fixed', top: 0, left: 0, right: 0, zIndex: 100,
      background: scrolled ? 'rgba(7,11,18,0.92)' : 'transparent',
      backdropFilter: scrolled ? 'blur(16px)' : 'none',
      borderBottom: scrolled ? '1px solid var(--border)' : '1px solid transparent',
      transition: 'all 0.3s ease',
      padding: '0 32px',
    }}>
      <div style={{
        maxWidth: 1200, margin: '0 auto',
        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
        height: 60,
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <div style={{
            width: 30, height: 30, borderRadius: 8,
            background: 'linear-gradient(135deg, var(--accent), #0284c7)',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontSize: 14, fontWeight: 800,
            color: 'white', fontFamily: 'var(--font-mono)',
          }}>PG</div>
          <span style={{ fontWeight: 700, fontSize: 15, letterSpacing: '-0.02em' }}>
            PipeGuard
          </span>
          <span className="badge badge-blue" style={{ marginLeft: 4 }}>Review II</span>
        </div>

        <div style={{ display: 'flex', gap: 4 }}>
          {sections.map((s, i) => (
            <a key={s} href={`#${ids[i]}`} style={{
              padding: '6px 12px', borderRadius: 6, textDecoration: 'none',
              fontSize: 13, color: 'var(--text-secondary)', fontWeight: 500,
              transition: 'color 0.2s, background 0.2s',
            }}
            onMouseEnter={e => { e.target.style.color = 'var(--text-primary)'; e.target.style.background = 'var(--surface-2)' }}
            onMouseLeave={e => { e.target.style.color = 'var(--text-secondary)'; e.target.style.background = 'transparent' }}
            >{s}</a>
          ))}
        </div>
      </div>
    </nav>
  )
}
