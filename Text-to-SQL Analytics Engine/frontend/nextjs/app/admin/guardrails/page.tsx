"use client";
import { useEffect, useState } from 'react';
import { getGuardrails, putGuardrails } from '../../../lib/api';

export default function GuardrailsAdmin() {
  const [cfg, setCfg] = useState<any>({ limit: 1000, allow_delete: false, allow_update: false, allow_drop: false, allow_insert: false });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    getGuardrails().then(res => {
      setCfg(res);
      setLoading(false);
    });
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    await putGuardrails(cfg);
    setMsg("Saved successfully!");
    setTimeout(() => setMsg(""), 3000);
    setSaving(false);
  };

  const Toggle = ({ label, field }: { label: string, field: string }) => (
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '1rem', background: 'rgba(255,255,255,0.02)', borderRadius: '0.5rem', border: '1px solid var(--border-color)' }}>
      <span>{label}</span>
      <input 
        type="checkbox" 
        checked={cfg[field]} 
        onChange={e => setCfg({ ...cfg, [field]: e.target.checked })} 
        style={{ width: '1.5rem', height: '1.5rem' }} 
      />
    </div>
  );

  return (
    <div className="glass-panel">
      <h2>Guardrails Configuration</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '2rem' }}>Configure row limits and allow/block specific SQL operations.</p>
      
      {loading ? <div className="loader" /> : (
        <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          
          <div style={{ padding: '1rem', background: 'rgba(255,255,255,0.02)', borderRadius: '0.5rem', border: '1px solid var(--border-color)' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem' }}>Maximum Row Limit</label>
            <input 
              type="number" 
              value={cfg.limit} 
              onChange={e => setCfg({ ...cfg, limit: parseInt(e.target.value) || 1000 })} 
              style={{ width: '200px' }}
            />
            <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginTop: '0.5rem' }}>Queries returning more rows will have a LIMIT clause injected or clamped.</p>
          </div>

          <h3>SQL Operations</h3>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            <Toggle label="Allow DELETE" field="allow_delete" />
            <Toggle label="Allow UPDATE" field="allow_update" />
            <Toggle label="Allow DROP" field="allow_drop" />
            <Toggle label="Allow INSERT" field="allow_insert" />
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
