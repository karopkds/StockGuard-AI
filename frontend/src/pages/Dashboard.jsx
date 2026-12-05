import { useEffect, useState } from 'react';
import { api } from '../api';

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/dashboard').then(setData)
      .catch(e => setError(e.message));
  }, []);

  return <>
    <h1>Inventory dashboard</h1>
    <p>Monitor seven-day stockout risk.</p>
    {error ? <p role="alert">{error}</p> : !data ?
      <p>Loading...</p> : <>
      <div className="cards">
        <section>Total products<h2>{data.total_products}</h2></section>
        <section>High risk<h2>{data.high_risk}</h2></section>
      </div>
      <section><h2>Product risk overview</h2>
        <table><thead><tr><th>Store</th><th>Product</th>
          <th>Stockout probability</th></tr></thead>
          <tbody>{data.risks.map(p => <tr key={p.id}>
            <td>{p.store_id}</td><td>{p.name}</td>
            <td>{(p.probability * 100).toFixed(1)}%</td>
          </tr>)}</tbody>
        </table>
        {!data.risks.length && <p>No risk records available.</p>}
      </section>
    </>}
  </>;
}
