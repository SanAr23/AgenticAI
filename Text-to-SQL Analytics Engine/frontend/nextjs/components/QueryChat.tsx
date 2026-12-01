"use client";

import { useState } from 'react';
import { runQuery } from '../lib/api';
import DataTable from './DataTable';

export default function QueryChat() {
  const [query, setQuery] = useState('Top 5 products by quantity sold');
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setError(null);
    try {
      const res = await runQuery(query);
      if (res.detail) {
        setError(res.detail);
        setResponse(null);
      } else {
        setResponse(res);
      }
    } catch (err) {
      setError('Failed to connect to the analytics engine.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-panel">
      <form onSubmit={handleSubmit} className="chat-input-wrapper">
        <input 
          value={query} 
          onChange={(e) => setQuery(e.target.value)} 
          placeholder="Ask a question about your data..."
          disabled={loading}
        />
        <button type="submit" disabled={loading || !query.trim()}>
          {loading ? <div className="loader" /> : 'Analyze'}
        </button>
      </form>

      {error && (
        <div style={{ color: '#f87171', marginBottom: '1rem', padding: '1rem', background: 'rgba(248, 113, 113, 0.1)', borderRadius: '0.5rem' }}>
          {error}
        </div>
      )}

      {response && (
        <div className="results-area">
          <div className="latency-badge">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            Generated in {response.latency_ms?.toFixed(2)}ms • {response.row_count} rows returned
          </div>
          
          <div className="sql-block">
            {response.sql}
          </div>

          {response.summary && (
            <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
              {response.summary}
            </p>
          )}

          <DataTable rows={response.rows} />
        </div>
      )}
    </div>
  );
}
