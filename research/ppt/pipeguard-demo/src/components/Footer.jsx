export default function Footer() {
  return (
    <footer style={{
      borderTop: '1px solid var(--border)',
      padding: '48px 32px',
      marginTop: 80,
      background: 'var(--surface)',
      fontFamily: 'var(--font-mono)',
      fontSize: 12,
    }}>
      <div style={{ maxWidth: 1200, margin: '0 auto', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 20 }}>
        <div>
          <div style={{ fontWeight: 700, fontSize: 14, color: 'var(--text-primary)', marginBottom: 4, fontFamily: 'var(--font-display)' }}>
            PipeGuard Architecture & Implementation Demo
          </div>
          <div style={{ color: 'var(--text-secondary)' }}>
            M.Tech Dissertation · Phase I (Second Review) · Renold Stephen R (Reg No: [student ID])
          </div>
          <div style={{ color: 'var(--text-muted)', marginTop: 4 }}>
            Supervisors: Dr. Karthikeyan H & Dr. Diana Jeba Jingle I
          </div>
        </div>

        <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
          <span className="badge badge-blue">Apache Airflow 2.9</span>
          <span className="badge badge-blue">dbt Core 1.8</span>
          <span className="badge badge-blue">PostgreSQL</span>
          <span className="badge badge-blue">River (ADWIN)</span>
          <span className="badge badge-blue">Scikit-Learn</span>
        </div>
      </div>
    </footer>
  )
}
