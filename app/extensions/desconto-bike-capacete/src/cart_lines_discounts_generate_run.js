// Regra do desafio: bike + capacete no mesmo carrinho = 10% de desconto nos dois.
// A identificação usa o "Tipo de produto" cadastrado no admin (Bicicleta / Capacete).

export const PERCENTUAL = 10;
const TIPO_BIKE = 'bicicleta';
const TIPO_CAPACETE = 'capacete';

function tipoDaLinha(linha) {
  if (linha.merchandise?.__typename !== 'ProductVariant') return '';
  return (linha.merchandise.product?.productType || '').trim().toLowerCase();
}

export function cartLinesDiscountsGenerateRun(input) {
  const semDesconto = { operations: [] };

  if (!input.discount.discountClasses.includes('PRODUCT')) return semDesconto;

  const bikes = input.cart.lines.filter((l) => tipoDaLinha(l) === TIPO_BIKE);
  const capacetes = input.cart.lines.filter((l) => tipoDaLinha(l) === TIPO_CAPACETE);
  if (bikes.length === 0 || capacetes.length === 0) return semDesconto;

  return {
    operations: [
      {
        productDiscountsAdd: {
          candidates: [
            {
              message: `Combo bike + capacete: ${PERCENTUAL}% off`,
              targets: [...bikes, ...capacetes].map((l) => ({ cartLine: { id: l.id } })),
              value: { percentage: { value: PERCENTUAL } },
            },
          ],
          selectionStrategy: 'ALL',
        },
      },
    ],
  };
}
