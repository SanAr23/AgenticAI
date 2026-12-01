"use client";
import { useEffect, useState } from 'react';
import { getConfig, putConfig } from '../../../lib/api';

export default function ConfigAdmin() {
  const [cfg, setCfg] = useState<any>({ model_provider: 'local', dialect: 'sqlite' });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    getConfig().then(res => {
      setCfg(res);
      setLoading(false);
    });
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    await putConfig(cfg);
    setMsg("Saved successfully!");
    setTimeout(() => setMsg(""), 3000);
    setSaving(false);
  };

  return (
    <div className="glass-panel">
      <h2>Model Configuration</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '2rem' }}>Configure the LLM provider and SQL dialect.</p>
      
      {loading ? <div className="loader" /> : (
        <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem', maxWidth: '500px' }}>
          
          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
            <label>Model Provider</label>
            <select 
              value={cfg.model_provider} 
              onChange={e => setCfg({ ...cfg, model_provider: e.target.value })}
              style={{ padding: '0.75rem', borderRadius: '0.5rem', background: 'rgba(255,255,255,0.05)', color: 'white', border: '1px solid var(--border-color)' }}
            >
              <option value="local">Local Fallback</option>
              <option value="gemini">Google Gemini</option>
              <option value="openai">OpenAI (Not Configured)</option>
              <option value="anthropic">Anthropic (Not Configured)</option>
            </select>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
            <label>SQL Dialect</label>
            <select 
              value={cfg.dialect} 
              onChange={e => setCfg({ ...cfg, dialect: e.target.value })}
              style={{ padding: '0.75rem', borderRadius: '0.5rem', background: 'rgba(255,255,255,0.05)', color: 'white', border: '1px solid var(--border-color)' }}
            >
              <option value="sqlite">SQLite</option>
              <option value="postgresql">PostgreSQL</option>
              <option value="mysql">MySQL</option>
            </select>
          </div>

          <div style={{ marginTop: '1rem', display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <button type="submit" disabled={saving}>{saving ? 'Saving...' : 'Save Configuration'}</button>
            {msg && <span style={{ color: 'var(--success)' }}>{msg}</span>}
          </div>
        </form>
      )}
    </div>
  );
}
