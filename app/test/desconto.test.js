import { test } from 'node:test';
import assert from 'node:assert/strict';
import { cartLinesDiscountsGenerateRun } from '../extensions/desconto-bike-capacete/src/cart_lines_discounts_generate_run.js';

const linha = (id, tipo) => ({ id, merchandise: { __typename: 'ProductVariant', product: { productType: tipo } } });
const entrada = (linhas, classes = ['PRODUCT']) => ({ cart: { lines: linhas }, discount: { discountClasses: classes } });

test('bike + capacete: 10% nas duas linhas', () => {
  const r = cartLinesDiscountsGenerateRun(entrada([linha('gid://1', 'Bicicleta'), linha('gid://2', 'Capacete')]));
  const c = r.operations[0].productDiscountsAdd.candidates[0];
  assert.equal(c.value.percentage.value, 10);
  assert.deepEqual(c.targets.map((t) => t.cartLine.id), ['gid://1', 'gid://2']);
});

test('só bike: sem desconto', () => {
  assert.deepEqual(cartLinesDiscountsGenerateRun(entrada([linha('gid://1', 'Bicicleta')])).operations, []);
});

test('só capacete: sem desconto', () => {
  assert.deepEqual(cartLinesDiscountsGenerateRun(entrada([linha('gid://2', 'Capacete')])).operations, []);
});

test('duas bikes e um capacete: desconto em todas', () => {
  const r = cartLinesDiscountsGenerateRun(entrada([linha('a', 'Bicicleta'), linha('b', 'bicicleta '), linha('c', 'Capacete')]));
  assert.equal(r.operations[0].productDiscountsAdd.candidates[0].targets.length, 3);
});

test('desconto sem classe PRODUCT: não aplica', () => {
  const r = cartLinesDiscountsGenerateRun(entrada([linha('a', 'Bicicleta'), linha('c', 'Capacete')], ['SHIPPING']));
  assert.deepEqual(r.operations, []);
});
