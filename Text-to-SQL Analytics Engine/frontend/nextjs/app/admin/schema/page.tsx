"use client";
import { useEffect, useState } from 'react';
import { getSchema, putSchema } from '../../../lib/api';

export default function SchemaAdmin() {
  const [data, setData] = useState<any>({});
  const [yamlStr, setYamlStr] = useState("");
  const [loading, setLoading] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => { 
    getSchema().then(res => {
      setData(res.data_dictionary);
      setYamlStr(JSON.stringify(res.data_dictionary, null, 2));
    }); 
  }, []);

  const handleSave = async () => {
    setLoading(true);
    try {
      const parsed = JSON.parse(yamlStr);
      await putSchema(parsed);
      setMsg("Saved successfully!");
      setTimeout(() => setMsg(""), 3000);
    } catch (e) {
      setMsg("Invalid JSON format");
    }
    setLoading(false);
  };

  return (
    <div className="glass-panel">
      <h2>Schema Manager</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '1rem' }}>Edit the data dictionary (JSON format).</p>
      
      <textarea 
        style={{ width: '100%', height: '500px', background: 'rgba(0,0,0,0.2)', color: '#a5b4fc', border: '1px solid var(--border-color)', borderRadius: '0.5rem', padding: '1rem', fontFamily: 'monospace' }}
        value={yamlStr}
        onChange={(e) => setYamlStr(e.target.value)}
      />
      
      <div style={{ marginTop: '1rem', display: 'flex', alignItems: 'center', gap: '1rem' }}>
        <button onClick={handleSave} disabled={loading}>{loading ? 'Saving...' : 'Save Schema'}</button>
        {msg && <span style={{ color: msg.includes('Invalid') ? '#f87171' : 'var(--success)' }}>{msg}</span>}
      </div>
    </div>
  );
}
