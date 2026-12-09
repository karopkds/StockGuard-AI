import { useState } from 'react';
import { api } from '../api';

export default function Assistant() {
  const [question, setQuestion] = useState('');
  const [reply, setReply] = useState(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  async function ask(e) {
    e.preventDefault();
    if (!question.trim()) return;
    setBusy(true); setError(''); setReply(null);
    try { setReply(await api('/chat', { question: question.trim() })); }
    catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  return <>
    <h1>Inventory AI assistant</h1>
    <section><form onSubmit={ask}>
      <label htmlFor="question">Ask an inventory question</label>
      <textarea id="question" required maxLength={1000}
        value={question} onChange={e => setQuestion(e.target.value)}
        placeholder="What should I do if stockout risk is high?" />
      <button disabled={busy || !question.trim()}>
        {busy ? 'Thinking...' : 'Ask assistant'}
      </button>
    </form></section>
    {error && <p role="alert">{error}</p>}
    {reply && <section>
      <h2>Answer</h2><p>{reply.answer}</p>
      <h3>Tools used and why</h3>
      {reply.tools.length ? <ul>{reply.tools.map((t, i) =>
        <li key={i}>{t.name}: {t.reason}</li>)}</ul> :
        <p>No tools used.</p>}
      <h3>Document sources</h3>
      {reply.sources.length ? <ul>{reply.sources.map((s, i) =>
        <li key={i}>{s}</li>)}</ul> : <p>No matching sources.</p>}
    </section>}
  </>;
}
