// Transforma o payload de pedido da Shopify em um registro curto para log/planilha.
export function resumoDoPedido(topico, pedido) {
  const itens = (pedido.line_items || []).map((i) => `${i.quantity}x ${i.title}${i.variant_title ? ` (${i.variant_title})` : ''}`);
  const temCombo =
    (pedido.discount_applications || []).some((d) => /bike \+ capacete/i.test(d.title || d.description || ''));
  return {
    evento: topico,
    pedido: pedido.name,
    cliente: pedido.customer ? `${pedido.customer.first_name || ''} ${pedido.customer.last_name || ''}`.trim() : 'Visitante',
    total: `${pedido.currency || 'BRL'} ${pedido.total_price}`,
    itens,
    combo_bike_capacete: temCombo,
    recebido_em: new Date().toISOString(),
  };
}
