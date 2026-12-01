"use client";
import { useEffect, useState } from 'react';
import { getLogs } from '../../../lib/api';

export default function LogsAdmin() {
  const [logs, setLogs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getLogs().then(res => {
      setLogs(res.logs ? res.logs.reverse() : []);
      setLoading(false);
    });
  }, []);

  return (
    <div className="glass-panel">
      <h2>Query Logs</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '2rem' }}>Monitor past queries, performance, and errors.</p>
      
      {loading ? <div className="loader" /> : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          {logs.map((log, i) => (
            <div key={i} style={{ border: `1px solid ${log.status.includes('error') ? '#ef4444' : 'var(--border-color)'}`, borderRadius: '0.5rem', padding: '1rem', background: 'rgba(255,255,255,0.02)' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <strong>{log.question}</strong>
                <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>{new Date(log.timestamp).toLocaleString()}</span>
              </div>
              
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginBottom: '1rem' }}>
                <div>
                  <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>Generated SQL</div>
                  <pre style={{ margin: 0, padding: '0.5rem', background: '#000', borderRadius: '0.25rem', fontSize: '0.8rem', color: '#a5b4fc', overflowX: 'auto' }}>{log.generated_sql}</pre>
                </div>
                <div>
                  <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>Executed SQL</div>
                  <pre style={{ margin: 0, padding: '0.5rem', background: '#000', borderRadius: '0.25rem', fontSize: '0.8rem', color: log.status === 'error' ? '#fca5a5' : '#86efac', overflowX: 'auto' }}>{log.executed_sql || 'N/A'}</pre>
                </div>
              </div>
              
              <div style={{ display: 'flex', gap: '2rem', fontSize: '0.85rem' }}>
                <span>Status: <span style={{ color: log.status.includes('error') ? '#ef4444' : 'var(--success)' }}>{log.status}</span></span>
                <span>Latency: {log.latency_ms?.toFixed(2)}ms</span>
                <span>Rows: {log.row_count}</span>
              </div>
              
              {log.error && <div style={{ marginTop: '0.5rem', color: '#ef4444', fontSize: '0.85rem' }}>Error: {log.error}</div>}
            </div>
          ))}
          {logs.length === 0 && <p>No logs available yet.</p>}
        </div>
      )}
    </div>
  );
}
