import { createHmac, timingSafeEqual } from 'node:crypto';

// A Shopify assina o corpo cru da requisição com o segredo do app (HMAC-SHA256, base64).
export function assinaturaValida(corpoCru, hmacRecebido, segredo) {
  if (!hmacRecebido || !segredo) return false;
  const esperado = createHmac('sha256', segredo).update(corpoCru).digest();
  const recebido = Buffer.from(hmacRecebido, 'base64');
  return recebido.length === esperado.length && timingSafeEqual(recebido, esperado);
}
