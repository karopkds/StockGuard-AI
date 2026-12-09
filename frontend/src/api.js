import { mockRequest } from './mock';

const base = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function api(path, body) {
  const method = body === undefined ? 'GET' : 'POST';

  if (import.meta.env.VITE_USE_MOCK === 'true') {
    return mockRequest(path, body);
  }

  const res = await fetch(base + path, {
    method,
    headers: body === undefined ? {} : {
      'Content-Type': 'application/json'
    },
    body: body === undefined ? undefined : JSON.stringify(body)
  });

  if (!res.ok) throw new Error(`Request failed (${res.status})`);
  return res.json();
}
