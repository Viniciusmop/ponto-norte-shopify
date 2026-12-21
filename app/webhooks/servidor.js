// Receptor de webhooks de pedidos (orders/create, orders/paid, orders/cancelled).
// Uso: SHOPIFY_API_SECRET=... PORT=3000 node webhooks/servidor.js
import { createServer } from 'node:http';
import { appendFile } from 'node:fs/promises';
import { assinaturaValida } from './verificar.js';
import { resumoDoPedido } from './pedidos.js';

const SEGREDO = process.env.SHOPIFY_API_SECRET;
const PORTA = Number(process.env.PORT || 3000);
const ARQUIVO_LOG = process.env.LOG_PEDIDOS || 'pedidos.log.jsonl';
const TOPICOS = new Set(['orders/create', 'orders/paid', 'orders/cancelled']);

export function criarServidor({ segredo = SEGREDO, registrar = registrarEmArquivo } = {}) {
  return createServer((req, res) => {
    if (req.method !== 'POST' || req.url !== '/webhooks/pedidos') {
      res.writeHead(404).end();
      return;
    }
    const partes = [];
    req.on('data', (p) => partes.push(p));
    req.on('end', async () => {
      const corpo = Buffer.concat(partes);
      if (!assinaturaValida(corpo, req.headers['x-shopify-hmac-sha256'], segredo)) {
        res.writeHead(401).end('assinatura inválida');
        return;
      }
      const topico = req.headers['x-shopify-topic'];
      if (!TOPICOS.has(topico)) {
        res.writeHead(200).end('ignorado');
        return;
      }
      // Responde rápido (a Shopify espera < 5 s) e processa em seguida.
      res.writeHead(200).end('ok');
      try {
        await registrar(resumoDoPedido(topico, JSON.parse(corpo.toString('utf8'))));
      } catch (erro) {
        console.error('Falha ao registrar pedido:', erro);
      }
    });
  });
}

async function registrarEmArquivo(resumo) {
  console.log(`[${resumo.evento}] ${resumo.pedido} · ${resumo.total} · ${resumo.itens.join(', ')}`);
  await appendFile(ARQUIVO_LOG, JSON.stringify(resumo) + '\n');
}

if (import.meta.url === `file://${process.argv[1]}`) {
  if (!SEGREDO) {
    console.error('Defina SHOPIFY_API_SECRET antes de iniciar.');
    process.exit(1);
  }
  criarServidor().listen(PORTA, () => console.log(`Webhooks ouvindo em http://localhost:${PORTA}/webhooks/pedidos`));
}
