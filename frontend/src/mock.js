const products = [
  { id: '0-38', store_id: 0, product_id: 38, name: 'Product 38' },
  { id: '1-52', store_id: 1, product_id: 52, name: 'Product 52' }
];

export async function mockRequest(path, body) {
  await new Promise(r => setTimeout(r, 350));

  if (path === '/products') return products;

  if (path === '/dashboard') return {
    total_products: 2,
    high_risk: 1,
    risks: [
      { ...products[0], probability: 0.78 },
      { ...products[1], probability: 0.21 }
    ]
  };

  if (path.endsWith('/history')) return [
    { date: '2024-04-01', sale_amount: 0.4 },
    { date: '2024-04-02', sale_amount: 0.6 }
  ];

  if (path === '/predict') return {
    prediction_id: 'demo-1',
    probability: 0.78,
    risk: 'High',
    horizon_days: 7,
    explanation: ['Recent stockout frequency (mock)']
  };

  if (path === '/chat') return {
    answer: 'Demo answer: review replenishment policy.',
    tools: [{
      name: 'search_inventory_docs',
      reason: 'Question concerns inventory policy'
    }],
    sources: ['replenishment_policy.md']
  };

  if (path === '/alerts' && body.approved === true)
    return { message: 'Mock alert only; no Slack message sent.' };

  throw new Error('Unknown mock request');
}
