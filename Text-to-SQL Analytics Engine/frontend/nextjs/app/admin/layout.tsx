import Link from 'next/link';

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return (
    <div style={{ display: 'flex', minHeight: '100vh' }}>
      <nav style={{ width: '250px', background: 'rgba(255,255,255,0.02)', borderRight: '1px solid var(--border-color)', padding: '2rem' }}>
        <h2 style={{ fontSize: '1.2rem', marginBottom: '2rem', color: 'var(--accent-color)' }}>Admin Panel</h2>
        <ul style={{ listStyle: 'none', padding: 0, display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          <li><Link href="/" style={{ color: 'var(--text-secondary)', textDecoration: 'none' }}>← Back to Chat</Link></li>
          <hr style={{ borderColor: 'var(--border-color)', margin: '1rem 0' }} />
          <li><Link href="/admin/schema" style={{ color: 'white', textDecoration: 'none' }}>Schema Manager</Link></li>
          <li><Link href="/admin/examples" style={{ color: 'white', textDecoration: 'none' }}>Examples Manager</Link></li>
          <li><Link href="/admin/logs" style={{ color: 'white', textDecoration: 'none' }}>Query Logs</Link></li>
          <li><Link href="/admin/guardrails" style={{ color: 'white', textDecoration: 'none' }}>Guardrails Config</Link></li>
          <li><Link href="/admin/config" style={{ color: 'white', textDecoration: 'none' }}>Model Config</Link></li>
        </ul>
      </nav>
      <main style={{ flex: 1, padding: '2rem 4rem' }}>
        {children}
      </main>
    </div>
  );
}
