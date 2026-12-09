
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
  const [alert, setAlert] = useState(null);

  // Retrieve real products from the backend
  useEffect(() => {
    api('/products')
      .then(data => setProducts(data.products))
      .catch(e => setError(e.message));
  }, []);

  // Generate stockout prediction
  async function predict(e) {
    e.preventDefault();

    setBusy(true);
    setError('');
    setResult(null);
    setHistory([]);
    setMessage('');
    setAlert(null);

    try {
      const historyData = await api(
        `/products/${id}/history`
      );

      setHistory(historyData.history);

      const predictionData = await api('/predict', {
        product_ref_id: Number(id)
      });

      setResult(predictionData);

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  // Create a pending alert
  async function createAlert() {
    setBusy(true);
    setError('');
    setMessage('');

    try {
      const alertMessage =
        `StockGuard AI - High Stockout Risk\n` +
        `Store: ${result.store_id}\n` +
        `Product: ${result.product_id}\n` +
        `Risk Score: ${(result.risk_score * 100).toFixed(2)}%\n` +
        `Forecast: ${result.forecast_start} to ${result.forecast_end}\n` +
        `Recommendation: Review inventory and replenishment requirements.`;

      const response = await api('/alerts', {
        prediction_id: result.prediction_id,
        message: alertMessage
      });

      setAlert(response);
      setMessage('Alert created. Awaiting human approval.');

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  // Human approval
  async function approveAlert() {
    setBusy(true);
    setError('');

    try {
      const response = await api(
        `/alerts/${alert.alert_id}/approve`,
        {}
      );

      setAlert(previous => ({
        ...previous,
        ...response
      }));

      setMessage('Alert approved. Ready to send to Slack.');

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  // Human rejection
  async function rejectAlert() {
    setBusy(true);
    setError('');

    try {
      const response = await api(
        `/alerts/${alert.alert_id}/reject`,
        {}
      );

      setAlert(previous => ({
        ...previous,
        ...response
      }));

      setMessage('Alert rejected. No Slack notification sent.');

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  // Send approved alert to Slack
  async function sendAlert() {
    setBusy(true);
    setError('');

    try {
      const response = await api(
        `/alerts/${alert.alert_id}/send`,
        {}
      );

      setAlert(previous => ({
        ...previous,
        ...response
      }));

      if (response.status === 'sent') {
        setMessage('Slack notification sent successfully.');
      } else {
        setMessage(
          `Alert delivery status: ${response.status}`
        );
      }

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  const unresolvedAlert =
    alert &&
    ['pending', 'approved'].includes(alert.status);

  return (
    <>
      <h1>Stockout Prediction</h1>

      <p>
        Predict seven-day stockout risk using historical
        inventory data and our trained machine learning model.
      </p>

      <section>
        <form onSubmit={predict}>

          <label htmlFor="product">
            Select store and product
          </label>

          <select
            id="product"
            required
            value={id}
            disabled={busy || unresolvedAlert}
            onChange={e => {
              setId(e.target.value);
              setResult(null);
              setHistory([]);
              setAlert(null);
              setMessage('');
              setError('');
            }}
          >
            <option value="">Choose a product</option>

            {products.map(p => (
              <option key={p.id} value={p.id}>
                Store {p.store_id} - Product {p.product_id}
                {' '}(Ref: {p.id})
              </option>
            ))}
          </select>

          <button disabled={!id || busy || unresolvedAlert}>
            Predict Risk
          </button>

        </form>
      </section>

      {busy && <p>Processing...</p>}

      {error && <p role="alert">{error}</p>}

      {/* Prediction results */}
      {result && (
        <section>

          <h2>{result.risk_level}</h2>

          <div className="cards">

            <section>
              Stockout Risk Score
              <h2>
                {(result.risk_score * 100).toFixed(2)}%
              </h2>
            </section>

            <section>
              Decision Threshold
              <h2>
                {(result.threshold * 100).toFixed(2)}%
              </h2>
            </section>

          </div>

          <p>
            <strong>Model:</strong> {result.model_name}
          </p>

          <p>
            <strong>Prediction ID:</strong> {result.prediction_id}
          </p>

          <p>
            <strong>Store:</strong> {result.store_id}
          </p>

          <p>
            <strong>Product:</strong> {result.product_id}
          </p>

          <p>
            <strong>Prediction Date:</strong> {result.prediction_date}
          </p>

          <p>
            <strong>Forecast Period:</strong>{' '}
            {result.forecast_start} to {result.forecast_end}
          </p>

          <h3>Prediction Decision</h3>

          <p>
            {result.risk_score >= result.threshold
              ? 'The model risk score meets or exceeds the decision threshold. This product is classified as high risk.'
              : 'The model risk score is below the decision threshold.'}
          </p>

          <p>
            The risk score is a model output, not a guaranteed
            probability of a future stockout.
          </p>

          <h3>Recommended Action</h3>

          <p>
            {result.prediction === 1
              ? 'Review inventory availability, recent sales and replenishment requirements.'
              : 'Continue routine inventory monitoring.'}
          </p>

          {/* Alert management */}
          <h3>Slack Alert Management</h3>

          {!alert && (
            <button
              disabled={busy || result.prediction !== 1}
              onClick={createAlert}
            >
              Create Slack Alert
            </button>
          )}

          {alert && (
            <>
              <p>
                <strong>Alert ID:</strong> {alert.alert_id}
              </p>

              <p>
                <strong>Alert Status:</strong>{' '}
                {alert.status.toUpperCase()}
              </p>

              {alert.status === 'pending' && (
                <div>
                  <button
                    disabled={busy}
                    onClick={approveAlert}
                  >
                    Approve Alert
                  </button>

                  {' '}

                  <button
                    disabled={busy}
                    onClick={rejectAlert}
                  >
                    Reject Alert
                  </button>
                </div>
              )}

              {alert.status === 'approved' && (
                <button
                  disabled={busy}
                  onClick={sendAlert}
                >
                  Send to Slack
                </button>
              )}
            </>
          )}

          <p role="status">{message}</p>

        </section>
      )}

      {/* Historical sales */}
      {history.length > 0 && (
        <section>

          <h2>Historical Sales Data</h2>

          <p>
            Total historical records: {history.length}
          </p>

          <table>
            <thead>
              <tr>
                <th>Date</th>
                <th>Sales</th>
                <th>Stockout Hours</th>
                <th>Stockout</th>
              </tr>
            </thead>

            <tbody>
              {history.map(h => (
                <tr key={h.dt}>
                  <td>{h.dt}</td>
                  <td>{h.sale_amount}</td>
                  <td>{h.stockout_hours}</td>
                  <td>
                    {h.daily_stockout === 1 ? 'Yes' : 'No'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

        </section>
      )}
    </>
  );
}
