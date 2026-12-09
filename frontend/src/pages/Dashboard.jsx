
import { useEffect, useState } from 'react';
import { api } from '../api';

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api('/dashboard')
      .then(setData)
      .catch(e => setError(e.message));
  }, []);

  return (
    <>
      <h1>Inventory Dashboard</h1>
      <p>
        Monitor inventory statistics and historical stockout trends.
      </p>

      {error ? (
        <p role="alert">{error}</p>
      ) : !data ? (
        <p>Loading...</p>
      ) : (
        <>
          <div className="cards">

            <section>
              Product-Store Combinations
              <h2>{data.total_products}</h2>
            </section>

            <section>
              Unique Products
              <h2>{data.unique_products}</h2>
            </section>

            <section>
              Total Stores
              <h2>{data.total_stores}</h2>
            </section>

            <section>
              Historical Stockout Rate
              <h2>{data.stockout_rate}%</h2>
            </section>

            <section>
              Total Predictions
              <h2>{data.total_predictions}</h2>
            </section>

            <section>
              Total Alerts
              <h2>{data.total_alerts}</h2>
            </section>

          </div>

          <section>
            <h2>Historical Inventory Overview</h2>

            <table>
              <thead>
                <tr>
                  <th>Metric</th>
                  <th>Value</th>
                </tr>
              </thead>

              <tbody>
                <tr>
                  <td>Total Historical Records</td>
                  <td>{data.total_records}</td>
                </tr>

                <tr>
                  <td>Stockout Records</td>
                  <td>{data.stockout_records}</td>
                </tr>

                <tr>
                  <td>Non-Stockout Records</td>
                  <td>{data.non_stockout_records}</td>
                </tr>

                <tr>
                  <td>Historical Stockout Rate</td>
                  <td>{data.stockout_rate}%</td>
                </tr>
              </tbody>
            </table>
          </section>
        </>
      )}
    </>
  );
}
