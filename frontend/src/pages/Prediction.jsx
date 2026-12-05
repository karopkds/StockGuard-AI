import { useEffect, useState } from 'react';
import { api } from '../api';

export default function Prediction() {
  const [products, setProducts] = useState([]);
  const [id, setId] = useState('');
  const [history, setHistory] = useState([]);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  const [sent, setSent] = useState(false);

  useEffect(() => {
    api('/products').then(setProducts)
      .catch(e => setError(e.message));
  }, []);

  async function predict(e) {
    e.preventDefault();
    const p = products.find(x => x.id === id);
    if (!p) return;
    setBusy(true); setError(''); setResult(null);
    setHistory([]); setMessage(''); setSent(false);
    try {
      setHistory(await api(`/products/${encodeURIComponent(id)}/history`));
      setResult(await api('/predict', {
        store_id: p.store_id, product_id: p.product_id
      }));
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  async function alertManager() {
    if (!window.confirm('Approve sending this alert?')) return;
    setBusy(true); setError('');
    try {
      const r = await api('/alerts', {
        prediction_id: result.prediction_id, approved: true
      });
      setMessage(r.message); setSent(true);
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  return <>
    <h1>Stockout prediction</h1>
    <section><form onSubmit={predict}>
      <label htmlFor="product">Select store and product</label>
      <select id="product" required value={id} disabled={busy}
        onChange={e => {
          setId(e.target.value); setResult(null);
          setHistory([]); setMessage(''); setSent(false);
        }}>
        <option value="">Choose a product</option>
        {products.map(p => <option key={p.id} value={p.id}>
          Store {p.store_id} - {p.name}
        </option>)}
      </select>
      <button disabled={!id || busy}>Predict risk</button>
    </form></section>
    {busy && <p>Processing...</p>}
    {error && <p role="alert">{error}</p>}
    {history.length > 0 && <section><h2>Sales history</h2>
      <table><thead><tr><th>Date</th><th>Sales</th></tr></thead>
        <tbody>{history.map(h => <tr key={h.date}>
          <td>{h.date}</td><td>{h.sale_amount}</td>
        </tr>)}</tbody>
      </table></section>}
    {result && <section><h2>{result.risk} risk</h2>
      <p>{(result.probability * 100).toFixed(1)}% probability
        within {result.horizon_days} days</p>
      <h3>Explanation</h3>
      <ul>{result.explanation.map((x, i) => <li key={i}>{x}</li>)}</ul>
      <button disabled={busy || sent || result.risk !== 'High'}
        onClick={alertManager}>Approve Slack alert</button>
      <p role="status">{message}</p>
    </section>}
  </>;
}
