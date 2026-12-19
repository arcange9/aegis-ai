'use client';
import { useState } from 'react';

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export default function MissionControl() {
  const [prompt, setPrompt] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt }),
      });
      const data = await res.json();
      setResponse(data.data?.summary || JSON.stringify(data));
    } catch (err) {
      const message = err instanceof Error ? err.message : String(err);
      setResponse(`Error: ${message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 p-8">
      <div className="max-w-4xl mx-auto space-y-6">
        <header className="border-b border-slate-800 pb-4">
          <h1 className="text-3xl font-bold tracking-tight text-emerald-400">Aegis AI Mission Control</h1>
          <p className="text-sm text-slate-400">Autonomous Agent Command &amp; Control Center</p>
        </header>

        <form onSubmit={handleSubmit} className="space-y-4 bg-slate-900 p-6 rounded-xl border border-slate-800">
          <div>
            <label className="block text-sm font-medium mb-2 text-slate-300">Agent Prompt / Task</label>
            <textarea
              rows={4}
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              className="w-full bg-slate-950 border border-slate-800 rounded-lg p-3 text-slate-100 focus:outline-none focus:border-emerald-500"
              placeholder="Ask Aegis AI to execute a task, inspect code, or run diagnostics..."
            />
          </div>
          <button
            type="submit"
            disabled={loading}
            className="bg-emerald-600 hover:bg-emerald-500 text-white font-semibold px-6 py-2.5 rounded-lg transition-all disabled:opacity-50"
          >
            {loading ? 'Executing...' : 'Deploy Agent Task'}
          </button>
        </form>

        {response && (
          <div className="bg-slate-900 p-6 rounded-xl border border-slate-800 space-y-2">
            <h3 className="text-sm font-semibold text-emerald-400 uppercase tracking-wider">Execution Output</h3>
            <pre className="whitespace-pre-wrap bg-slate-950 p-4 rounded-lg text-sm text-slate-300 font-mono border border-slate-800">{response}</pre>
          </div>
        )}
      </div>
    </main>
  );
}
