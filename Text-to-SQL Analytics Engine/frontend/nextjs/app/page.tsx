import QueryChat from "../components/QueryChat";

export default function Page() {
  return (
    <main>
      <h1>Text-to-SQL Analytics</h1>
      <div style={{ marginBottom: '4rem', textAlign: 'center', color: 'var(--text-secondary)' }}>
        <p>Ask natural language questions about your e-commerce data.</p>
        <div style={{ display: 'flex', gap: '0.5rem', justifyContent: 'center', marginTop: '1rem', flexWrap: 'wrap' }}>
          {['Top products', 'Monthly revenue', 'Recent payments', 'Shipping status'].map(tag => (
            <span key={tag} style={{ fontSize: '0.75rem', padding: '0.25rem 0.75rem', borderRadius: '1rem', background: 'rgba(255,255,255,0.05)', border: '1px solid var(--border-color)' }}>
              {tag}
            </span>
          ))}
        </div>
      </div>
      <QueryChat />
    </main>
  );
}
