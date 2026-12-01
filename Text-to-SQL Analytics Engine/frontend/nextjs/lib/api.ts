export async function runQuery(question: string){
  const res = await fetch('http://localhost:8000/query', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({question, debug:true})});
  return res.json();
}
export async function getSchema(){ const r= await fetch('http://localhost:8000/admin/schema'); return r.json(); }
export async function putSchema(data:any){ const r = await fetch('http://localhost:8000/admin/schema',{method:'PUT', headers:{'Content-Type':'application/json'}, body: JSON.stringify({data_dictionary:data})}); return r.json(); }
export async function listExamples(){ const r = await fetch('http://localhost:8000/admin/examples'); return r.json(); }
export async function getGuardrails(){ const r = await fetch('http://localhost:8000/admin/guardrails'); return r.json(); }
export async function putGuardrails(cfg:any){ const r = await fetch('http://localhost:8000/admin/guardrails',{method:'PUT', headers:{'Content-Type':'application/json'}, body: JSON.stringify(cfg)}); return r.json(); }
export async function getConfig(){ const r = await fetch('http://localhost:8000/admin/config'); return r.json(); }
export async function putConfig(cfg:any){ const r = await fetch('http://localhost:8000/admin/config',{method:'PUT', headers:{'Content-Type':'application/json'}, body: JSON.stringify(cfg)}); return r.json(); }
export async function addExample(ex:any){ const r = await fetch('http://localhost:8000/admin/examples',{method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(ex)}); return r.json(); }
export async function deleteExample(id:string){ const r = await fetch(`http://localhost:8000/admin/examples/${id}`,{method:'DELETE'}); return r.json(); }
export async function getLogs(){ const r = await fetch('http://localhost:8000/admin/logs'); return r.json(); }
