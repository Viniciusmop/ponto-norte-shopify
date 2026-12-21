# Loja Ponto Norte – tema Shopify

Tema da **Loja Ponto Norte**, uma loja fictícia de bicicletas montadas sob encomenda, feito como case para o desafio de desenvolvedor Shopify júnior.

O tema parte do [Dawn](https://github.com/Shopify/dawn), o tema de referência da Shopify (licença MIT), e adiciona seções próprias, ficha técnica com metaobject e o carrinho lateral.

- **Loja de desenvolvimento:** `case-vinicius.myshopify.com` (protegida por senha, que envio junto com a entrega)
- **Loja publicada:** https://case-vinicius.myshopify.com (loja de desenvolvimento, protegida por senha: a senha vai junto com a entrega)
- **Vídeo de apresentação:** _(colar aqui o link do vídeo)_

---

## O que foi entregue

| Item do desafio | Status | Onde está |
|---|---|---|
| 1. Catálogo: 5 bicicletas com variantes de tamanho e cor, 2 coleções | ✅ | Admin da loja (importado por CSV) |
| 2. Home com 3 seções editáveis pelo lojista | ✅ | `sections/pn-destaque.liquid`, `sections/pn-grade-produtos.liquid`, `sections/pn-chamada-acao.liquid` |
| 3. Página de produto com especificações (metaobject) e seletor de variante | ✅ | `sections/pn-especificacoes.liquid` + seletor de variante do Dawn |
| 4. Carrinho lateral sem recarregar a página | ✅ | Carrinho "drawer" do Dawn, ativado em `config/settings_data.json` |
| 5. Desconto bicicleta + capacete (Shopify Functions) | ⏳ Não feito | Ver "O que ficou de fora" |
| 6. Histórico de pedidos via webhooks | ⏳ Não feito | Ver "O que ficou de fora" |

Além das 3 seções pedidas, a home tem uma quarta seção editável, **Na trilha** (`sections/pn-na-trilha.liquid`): foto, texto e números de destaque em blocos.

Todas as seções novas começam com **`pn-`** (de Ponto Norte), para separar o que é meu do que é do Dawn.

---

## Como rodar

**Pré-requisitos:** Node.js 22.12+, Git 2.28+ e a [Shopify CLI](https://shopify.dev/docs/api/shopify-cli).

```bash
git clone https://github.com/Viniciusmop/ponto-norte-shopify.git
cd ponto-norte-shopify
shopify theme dev --store SUA-LOJA.myshopify.com
```

O preview abre em `http://127.0.0.1:9292`. Para conferir os avisos de qualidade:

```bash
shopify theme check
```

### Dados que o tema espera encontrar na loja

A seção de especificações lê dados cadastrados no admin. Para reproduzir em outra loja:

1. **Metaobject** `Especificações` (tipo `especificacoes`), com quatro campos de texto de uma linha: `quadro`, `rodas`, `cambio`, `peso`. Acesso pela vitrine (Storefront) ligado.
2. **Metafield de produto** `custom.especificacoes`, do tipo referência de metaobject, apontando para `Especificações`.
3. Uma entrada de especificações por bicicleta, ligada ao produto.

Os produtos foram cadastrados por importação de CSV. As ilustrações dos produtos ficam no branch [`imagens-produtos`](https://github.com/Viniciusmop/ponto-norte-shopify/tree/imagens-produtos), junto com o script que as desenha.

---

## Decisões técnicas

- **Dawn como base.** É o tema de referência da Shopify, já tem acessibilidade, performance e os padrões do Online Store 2.0. O trabalho foi construir em cima dele, sem reescrever o que já funciona bem.
- **Nada de texto ou imagem fixos no código.** Títulos, textos, botões, links, imagens, cores e espaçamentos das seções vêm do `{% schema %}` e podem ser trocados pelo lojista no editor de temas.
- **Grade de produtos reaproveita o `card-product` do Dawn.** O card do Dawn já traz preço, selo de promoção, segunda foto e acessibilidade; reescrever seria mais código com mais chance de erro, e mantém a grade igual ao resto da loja.
- **Especificações com metaobject + blocos.** Os dados técnicos ficam num metaobject (um cadastro por bicicleta, reaproveitável e com campos tipados), e cada linha da tabela é um bloco no editor. Assim o lojista escolhe rótulo, ordem e quais campos aparecem, sem mexer em código. A leitura do campo é dinâmica: `specs[block.settings.campo]`.
- **HTML semântico na ficha técnica.** Pares rótulo/valor usam `<dl>`, `<dt>` e `<dd>`; linhas sem valor não são exibidas.
- **Carrinho lateral nativo do Dawn.** O carrinho "drawer" já usa a Cart API (`/cart/add.js`, `/cart/change.js`) e atualiza a gaveta sem recarregar a página. Ativar e entender esse fluxo foi mais seguro do que reimplementar.
- **Identidade visual de mountain bike.** Pesquisei sites de marcas de MTB e temas da Shopify para o segmento e segui os padrões que se repetem: destaque em tela cheia com foto de trilha, títulos condensados em caixa alta (Oswald), paleta de terra e mata com um laranja de destaque. As cores ficam nos esquemas de cores do Dawn (editáveis pelo lojista); o que não é configuração está em `assets/pn-tema.css`, carregado depois do `base.css`.
- **Botões com canto cortado.** Os botões cheios do tema inteiro (inclusive "Adicionar ao carrinho") têm o canto inferior direito cortado na diagonal via `clip-path`, e os das seções `pn-*` ganham uma seta (`snippets/pn-seta.liquid`) que avança no hover.
- **Recorte de cordilheira reutilizável.** O snippet `snippets/pn-cordilheira.liquid` desenha um SVG na base do destaque, pintado com a cor de fundo da seção seguinte (o lojista escolhe o esquema), para as seções se encaixarem.
- **Padrões do Dawn nas seções novas:** espaçamento responsivo por `section.id`, esquemas de cores (`color_scheme`), `image_tag` com vários tamanhos e `loading`/`fetchpriority` no banner, `block.shopify_attributes` para o editor reconhecer os blocos.

---

## O que ficou de fora

- **Item 5 – desconto bicicleta + capacete (Shopify Functions)** e **item 6 – webhooks de pedido:** priorizei deixar os itens obrigatórios (1 a 4) completos e testados. O caminho seria partir do [discounts-reference-app](https://github.com/Shopify/discounts-reference-app) e do [app template](https://github.com/Shopify/shopify-app-template-react-router) oficiais da Shopify.
- **Fotos reais dos produtos:** usei ilustrações geradas por código, uma por cor, para garantir que a imagem troque junto com a variante. Numa loja real entrariam fotos de estúdio.
- **Aviso do editor em `pn-especificacoes`:** a mensagem mostrada só dentro do editor de temas, quando o produto não tem especificações, está escrita direto no código; o ideal é movê-la para `locales/`.
- **Rótulos do `{% schema %}` em português fixo:** o Dawn usa chaves de tradução (`t:`); nas seções novas os rótulos do editor estão direto em português.

---

## Uso de IA

O desafio permite IA desde que cada trecho seja explicado. Usei o Claude (Anthropic) como assistente:

| O que | Como a IA ajudou | O que eu revisei / ajustei |
|---|---|---|
| Plano de estudo e organização | Montou o cronograma e a lista de tarefas a partir do roteiro | Escolhi o escopo (itens 1 a 4 primeiro) |
| Configuração do ambiente | Guiou a instalação de Node, Git, Shopify CLI e VS Code | Executei e validei cada passo |
| As 4 seções `pn-*` | Escreveu o código inicial com explicação linha a linha | Revisei cada seção e testei no preview e no editor |
| CSV de produtos | Gerou o arquivo com as 5 bicicletas, variantes e o capacete | Conferi a importação no admin |
| Metaobject e metafield | Fez o cadastro no admin pelo navegador | Conferi chaves (`cambio` sem acento) e o resultado na loja |
| Ilustrações dos produtos | Escreveu o script `draw_bikes.py` que desenha as bikes | Validei as cores contra as variantes |
| Commits e README | Organizou os commits por etapa e redigiu este README | Revisei o texto e as decisões descritas |

---

## Créditos

- Fotos (Unsplash, licença gratuita), guardadas nos Arquivos da loja e não no repositório:
  - Home: [Nathanaël Desmeules](https://unsplash.com/photos/mWPdKMZPEpU) (destaque), [Chip Vincent](https://unsplash.com/photos/MqpjE65wtqA) (Na trilha), [Mick Haupt](https://unsplash.com/photos/9ZDh5JLYJRw) (chamada para ação).
  - Produtos: boris misevic, Tao Yuan, Tim Foster, Josh Lasley, Éole Wind, Dmitrii Vaccinium, Leoguar Electric Bikes, PJH, Emma Shulzhenko, Carl Nenzen Loven e bady abbas. As cores das variantes foram nomeadas de acordo com as fotos.
- Fontes: Oswald (títulos) e Assistant (texto), da biblioteca de fontes da Shopify.
- Tema base: [Shopify Dawn](https://github.com/Shopify/dawn) – Copyright Shopify Inc., licença MIT (ver `LICENSE.md`).
