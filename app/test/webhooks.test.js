import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHmac } from 'node:crypto';
import { assinaturaValida } from '../webhooks/verificar.js';
import { resumoDoPedido } from '../webhooks/pedidos.js';
import { criarServidor } from '../webhooks/servidor.js';

const SEGREDO = 'segredo-de-teste';
const assinar = (corpo) => createHmac('sha256', SEGREDO).update(corpo).digest('base64');
const pedido = {
  name: '#1001',
  currency: 'BRL',
  total_price: '4499.10',
  customer: { first_name: 'Ana', last_name: 'Souza' },
  line_items: [
    { quantity: 1, title: 'Serra MTB 29', variant_title: 'M / Grafite' },
    { quantity: 1, title: 'Capacete Norte', variant_title: 'M' },
  ],
  discount_applications: [{ title: 'Combo bike + capacete: 10% off' }],
};

test('assinatura correta é aceita e adulterada é recusada', () => {
  const corpo = Buffer.from(JSON.stringify(pedido));
  assert.equal(assinaturaValida(corpo, assinar(corpo), SEGREDO), true);
  assert.equal(assinaturaValida(Buffer.from('{}'), assinar(corpo), SEGREDO), false);
  assert.equal(assinaturaValida(corpo, undefined, SEGREDO), false);
});

test('resumo do pedido', () => {
  const r = resumoDoPedido('orders/paid', pedido);
  assert.equal(r.pedido, '#1001');
  assert.equal(r.cliente, 'Ana Souza');
  assert.equal(r.total, 'BRL 4499.10');
  assert.deepEqual(r.itens, ['1x Serra MTB 29 (M / Grafite)', '1x Capacete Norte (M)']);
  assert.equal(r.combo_bike_capacete, true);
});

test('servidor: 200 com assinatura válida, 401 sem', async () => {
  const registrados = [];
  const srv = criarServidor({ segredo: SEGREDO, registrar: async (r) => registrados.push(r) });
  await new Promise((ok) => srv.listen(0, ok));
  const url = `http://127.0.0.1:${srv.address().port}/webhooks/pedidos`;
  const corpo = JSON.stringify(pedido);

  const ok = await fetch(url, { method: 'POST', body: corpo, headers: { 'x-shopify-topic': 'orders/create', 'x-shopify-hmac-sha256': assinar(corpo) } });
  assert.equal(ok.status, 200);
  const ruim = await fetch(url, { method: 'POST', body: corpo, headers: { 'x-shopify-topic': 'orders/create', 'x-shopify-hmac-sha256': 'xxx' } });
  assert.equal(ruim.status, 401);

  await new Promise((r) => setTimeout(r, 50));
  srv.close();
  assert.equal(registrados.length, 1);
  assert.equal(registrados[0].evento, 'orders/create');
});
