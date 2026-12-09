
import { useState } from 'react';
import { api } from '../api';

export default function Assistant() {
  const [question, setQuestion] = useState('');
  const [reply, setReply] = useState(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  // Submit question to the AI agent
  async function ask(e) {
    e.preventDefault();

    if (!question.trim()) return;

    setBusy(true);
    setError('');
    setReply(null);

    try {
      const response = await api('/chat', {
        question: question.trim()
      });

      setReply(response);

    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }

  // Convert internal tool names into readable labels
  function toolName(tool) {
    const names = {
      prediction_tool: 'Stockout Prediction Tool',
      knowledge_tool: 'Inventory Knowledge Tool',
      both: 'Prediction Tool + Knowledge Tool',
      none: 'No Tool Selected'
    };

    return names[tool] || tool || 'Unknown';
  }

  const prediction = reply?.prediction;
  const knowledge = reply?.knowledge;
  const sources = knowledge?.sources || [];

  return (
    <>
      <h1>Inventory AI Assistant</h1>

      <p>
        Ask questions about stockout predictions,
        inventory policies and replenishment strategies.
      </p>

      {/* Question form */}
      <section>
        <form onSubmit={ask}>

          <label htmlFor="question">
            Ask an inventory question
          </label>

          <textarea
            id="question"
            required
            maxLength={1000}
            value={question}
            disabled={busy}
            onChange={e => setQuestion(e.target.value)}
            placeholder="What should I do if stockout risk is high?"
          />

          <button disabled={busy || !question.trim()}>
            {busy ? 'Thinking...' : 'Ask Assistant'}
          </button>

        </form>
      </section>

      {/* Example questions */}
      <section>
        <h3>Example Questions</h3>

        <ul>
          <li>
            Predict stockout risk for product reference ID 1.
          </li>

          <li>
            What is the inventory replenishment policy?
          </li>

          <li>
            Predict stockout risk for product reference ID 1
            and explain the replenishment policy.
          </li>

          <li>
            When should a stockout risk be escalated?
          </li>
        </ul>
      </section>

      {busy && (
        <p>
          AI agent is processing your question...
        </p>
      )}

      {error && (
        <p role="alert">{error}</p>
      )}

      {reply && (
        <>

          {/* Agent tool selection */}
          <section>
            <h2>AI Agent Decision</h2>

            <p>
              <strong>Question:</strong>{' '}
              {reply.question}
            </p>

            <p>
              <strong>Selected Tool:</strong>{' '}
              {toolName(reply.selected_tool)}
            </p>

            <h3>Why This Tool Was Selected</h3>

            <p>
              {reply.reason || 'No routing reason provided.'}
            </p>
          </section>

          {/* Machine learning prediction */}
          {prediction && (
            <section>
              <h2>Stockout Prediction Result</h2>

              {prediction.error ? (
                <p role="alert">{prediction.error}</p>
              ) : (
                <>
                  <h3>{prediction.risk_level}</h3>

                  <div className="cards">

                    <section>
                      Stockout Risk Score
                      <h2>
                        {typeof prediction.risk_score === 'number'
                          ? `${(prediction.risk_score * 100).toFixed(2)}%`
                          : 'Unavailable'}
                      </h2>
                    </section>

                    <section>
                      Decision Threshold
                      <h2>
                        {typeof prediction.threshold === 'number'
                          ? `${(prediction.threshold * 100).toFixed(2)}%`
                          : 'Unavailable'}
                      </h2>
                    </section>

                  </div>

                  <p>
                    <strong>Prediction ID:</strong>{' '}
                    {prediction.prediction_id}
                  </p>

                  <p>
                    <strong>Product Reference ID:</strong>{' '}
                    {prediction.product_ref_id}
                  </p>

                  <p>
                    <strong>Store ID:</strong>{' '}
                    {prediction.store_id}
                  </p>

                  <p>
                    <strong>Product ID:</strong>{' '}
                    {prediction.product_id}
                  </p>

                  <p>
                    <strong>Model:</strong>{' '}
                    {prediction.model_name}
                  </p>

                  <p>
                    <strong>Forecast Period:</strong>{' '}
                    {prediction.forecast_start} to{' '}
                    {prediction.forecast_end}
                  </p>

                  <p>
                    The risk score is a model output,
                    not a guaranteed probability of a
                    future stockout.
                  </p>
                </>
              )}
            </section>
          )}

          {/* RAG knowledge answer */}
          {knowledge && (
            <section>
              <h2>Inventory Knowledge Answer</h2>

              <p style={{ whiteSpace: 'pre-wrap' }}>
                {knowledge.answer ||
                  'No matching knowledge answer found.'}
              </p>
            </section>
          )}

          {/* RAG document sources */}
          <section>
            <h2>Document Sources</h2>

            {sources.length > 0 ? (
              <table>
                <thead>
                  <tr>
                    <th>Source Document</th>
                    <th>Section</th>
                    <th>Similarity Score</th>
                  </tr>
                </thead>

                <tbody>
                  {sources.map((source, index) => (
                    <tr key={index}>

                      <td>{source.source}</td>

                      <td>{source.heading}</td>

                      <td>
                        {typeof source.similarity_score === 'number'
                          ? source.similarity_score.toFixed(4)
                          : 'N/A'}
                      </td>

                    </tr>
                  ))}
                </tbody>
              </table>
            ) : (
              <p>No matching document sources.</p>
            )}
          </section>

          {/* No matching tool */}
          {reply.selected_tool === 'none' && (
            <section>
              <h2>No Matching Tool</h2>

              <p>
                Please ask a question related to inventory,
                stockout prediction or replenishment policies.
              </p>
            </section>
          )}

        </>
      )}
    </>
  );
}
