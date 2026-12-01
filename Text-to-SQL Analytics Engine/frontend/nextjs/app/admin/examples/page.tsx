"use client";
import { useEffect, useState } from 'react';
import { listExamples, addExample, deleteExample } from '../../../lib/api';

export default function ExamplesAdmin() {
  const [examples, setExamples] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [newQuestion, setNewQuestion] = useState("");
  const [newSql, setNewSql] = useState("");

  const loadExamples = () => {
    setLoading(true);
    listExamples().then(res => {
      setExamples(res.examples || []);
      setLoading(false);
    });
  };

  useEffect(() => { loadExamples(); }, []);

  const handleAdd = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newQuestion || !newSql) return;
    await addExample({ question: newQuestion, sql: newSql });
    setNewQuestion("");
    setNewSql("");
    loadExamples();
  };

  const handleDelete = async (id: string) => {
    await deleteExample(id);
    loadExamples();
  };

  return (
    <div className="glass-panel">
      <h2>Examples Manager</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '2rem' }}>Manage few-shot examples used by the LLM context.</p>

      <form onSubmit={handleAdd} style={{ display: 'flex', flexDirection: 'column', gap: '1rem', marginBottom: '2rem', padding: '1rem', background: 'rgba(255,255,255,0.02)', borderRadius: '0.5rem' }}>
        <h3>Add New Example</h3>
        <input placeholder="Natural Language Question" value={newQuestion} onChange={e => setNewQuestion(e.target.value)} />
        <textarea placeholder="SQL Query" value={newSql} onChange={e => setNewSql(e.target.value)} style={{ background: 'rgba(255,255,255,0.05)', color: 'white', border: '1px solid var(--border-color)', borderRadius: '0.5rem', padding: '1rem', fontFamily: 'monospace', minHeight: '100px' }} />
        <button type="submit" style={{ width: 'fit-content' }}>Add Example</button>
      </form>

      {loading ? <div className="loader" /> : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          {examples.map(ex => (
            <div key={ex.id} style={{ border: '1px solid var(--border-color)', borderRadius: '0.5rem', padding: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <div style={{ flex: 1 }}>
                  <strong>Q: {ex.question}</strong>
                  <pre style={{ background: 'rgba(0,0,0,0.3)', padding: '0.5rem', borderRadius: '0.25rem', marginTop: '0.5rem', color: '#a5b4fc', fontSize: '0.9rem', whiteSpace: 'pre-wrap' }}>{ex.sql}</pre>
                </div>
                <button onClick={() => handleDelete(ex.id)} style={{ background: '#ef4444', padding: '0.5rem 1rem', fontSize: '0.8rem' }}>Delete</button>
              </div>
            </div>
          ))}
          {examples.length === 0 && <p>No examples found.</p>}
        </div>
      )}
    </div>
  );
}
