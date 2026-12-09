
const base =
  import.meta.env.VITE_API_URL ||
  'http://127.0.0.1:8000';

export async function api(path, body) {
  const method = body === undefined ? 'GET' : 'POST';

  const res = await fetch(base + path, {
    method,

    headers: body === undefined ? {} : {
      'Content-Type': 'application/json'
    },

    body: body === undefined
      ? undefined
      : JSON.stringify(body)
  });

  const data = await res.json();

  if (!res.ok) {
    const message =
      typeof data.detail === 'string'
        ? data.detail
        : `Request failed (${res.status})`;

    throw new Error(message);
  }

  return data;
}
