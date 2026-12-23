# Loja Ponto Norte · tema Shopify

Tema de uma loja fictícia de **mountain bikes montadas sob encomenda**, desenvolvido como case para o desafio de desenvolvedor Shopify júnior.

O ponto de partida é o [Dawn](https://github.com/Shopify/dawn), tema de referência da Shopify. Sobre ele construí seções próprias editáveis pelo lojista, uma ficha técnica alimentada por metaobject, o carrinho lateral e uma identidade visual inspirada em marcas de mountain bike.

| | |
|---|---|
| **Loja** | https://case-vinicius.myshopify.com |
| **Senha de visitante** | `skotru` (lojas de desenvolvimento da Shopify não podem ficar abertas ao público; essa senha só libera a vitrine) |
| **Vídeo** | _(link do vídeo)_ |
| **Stack** | Shopify Online Store 2.0 · Liquid · CSS · Shopify CLI · Theme Check · GitHub Actions |

---

## Prints

| Home | Produtos |
|---|---|
| ![Home com o destaque](docs/prints/01-home.jpg) | ![Grade de produtos](docs/prints/02-produtos.jpg) |
| **Seção Na trilha** | **Página de produto** |
| ![Seção Na trilha](docs/prints/03-na-trilha.jpg) | ![Página de produto](docs/prints/04-produto.jpg) |

![Carrinho lateral aberto](docs/prints/05-carrinho.jpg)

---

## Sumário

1. [Prints](#prints)
1. [O que foi entregue](#o-que-foi-entregue)
2. [Estrutura do código](#estrutura-do-código)
3. [Como rodar](#como-rodar)
4. [Decisões técnicas](#decisões-técnicas)
5. [Histórico de desenvolvimento](#histórico-de-desenvolvimento)
6. [O que ficou de fora](#o-que-ficou-de-fora)
7. [Uso de IA](#uso-de-ia)
8. [Créditos](#créditos)

---

## O que foi entregue

| Item do desafio | Status | Onde está |
|---|---|---|
| 1. Catálogo com 5 bicicletas, variantes de tamanho e cor, 2 coleções | ✅ | Admin da loja, importado por CSV (`dados/produtos-ponto-norte.csv`) |
| 2. Home com 3 seções editáveis pelo lojista | ✅ (4 seções) | `pn-destaque`, `pn-grade-produtos`, `pn-na-trilha`, `pn-chamada-acao` |
| 3. Página de produto com especificações via metaobject e seletor de variante que troca preço e imagem | ✅ | `pn-especificacoes` + seletor de variante do Dawn |
| 4. Carrinho lateral que funciona sem recarregar a página | ✅ | Carrinho *drawer* do Dawn, ativado em `config/settings_data.json` |
| 5. Desconto de 10% em bicicleta + capacete (Shopify Functions) | ✅ Bônus | `app/extensions/desconto-bike-capacete` |
| 6. App de webhooks para pedidos | ✅ Bônus | `app/webhooks` |

Além do roteiro, a loja foi tratada como um site publicado de verdade:

- **Marca:** nome Ponto Norte, logo e favicon próprios.
- **Institucional:** página *Sobre* (história, como montamos, valores e números), *Perguntas frequentes* com 16 respostas em 3 grupos, *Contato*; políticas de frete, trocas, termos e privacidade; rodapé com menus *Institucional* e *Ajuda* e newsletter.
- **Navegação:** menu principal com submenus por tipo de bike (Mountain Bike, Urbanas e Gravel), Acessórios, Sobre e Ajuda, seguindo o padrão das lojas de bicicleta pesquisadas.
- **Catálogo:** coleções com descrição e banner, coleção *Acessórios*, ficha técnica também no capacete (template `product.capacete`) e "Você também pode gostar" na página de produto.

A loja está toda em português (idioma padrão pt-BR, menus e páginas traduzidos).

---

## Estrutura do código

Todo arquivo criado por mim começa com **`pn-`** (de Ponto Norte), para separar o código próprio do código do Dawn.

```
sections/
  pn-destaque.liquid        Banner da home: foto, textos, botão e recorte de cordilheira
  pn-grade-produtos.liquid  Grade de produtos de uma coleção (usa o card-product do Dawn)
  pn-na-trilha.liquid       Foto + texto + números de destaque em blocos
  pn-chamada-acao.liquid    Faixa final com foto de fundo opcional e até 2 botões
  pn-especificacoes.liquid  Ficha técnica da bicicleta, lida do metaobject
snippets/
  pn-cordilheira.liquid     SVG da cordilheira que "encaixa" uma seção na outra
  pn-seta.liquid            Seta dos botões
assets/
  pn-tema.css               Ajustes globais de identidade (tipografia, botões, detalhes)
templates/
  index.json                Home montada com as seções pn-*
  product.json              Página de produto com a ficha técnica e vantagens
  product.capacete.json     Variação da página de produto com a ficha do capacete
  page.sobre.json           Página Sobre (história, processo, valores, números)
  page.faq.json             Perguntas frequentes em 3 grupos de acordeão
sections/footer-group.json  Rodapé com marca, menus e newsletter
config/
  settings_data.json        Cores, fontes, logo, favicon e carrinho lateral
dados/
  produtos-ponto-norte.csv  Catálogo para importar no admin
app/                        Itens bônus (não vai para o tema)
  extensions/desconto-bike-capacete/  Shopify Function de desconto
  webhooks/                 Receptor de webhooks de pedidos
  test/                     Testes com node:test
```

---

## Como rodar

**Pré-requisitos:** Node.js 22.12+, Git e a [Shopify CLI](https://shopify.dev/docs/api/shopify-cli).

```bash
git clone https://github.com/Viniciusmop/ponto-norte-shopify.git
cd ponto-norte-shopify
shopify theme dev --store SUA-LOJA.myshopify.com
```

O preview local abre em `http://127.0.0.1:9292`. Para checar a qualidade do código:

```bash
shopify theme check
```

### App bônus (desconto e webhooks)

```bash
cd app
npm test                          # 8 testes: regra do desconto e webhooks
shopify app config link           # liga a pasta a um app no Partners
shopify app deploy                # publica a Function e as inscrições de webhook
```

Depois do deploy, crie o desconto em *Descontos → Criar desconto → Desconto bike + capacete* (tipo automático). Para receber os pedidos localmente:

```bash
SHOPIFY_API_SECRET=segredo-do-app npm run webhooks   # ouve em :3000/webhooks/pedidos
```

Exponha a porta com um túnel (por exemplo `cloudflared tunnel --url http://localhost:3000`) e troque `uri` em `shopify.app.toml` pelo endereço gerado.

### Dados que a loja precisa ter

1. **Produtos:** importar `dados/produtos-ponto-norte.csv` em *Produtos → Importar*. As coleções *Bicicletas Urbanas* e *Mountain Bikes* são criadas na importação.
2. **Metaobject** `Especificações` (tipo `especificacoes`) com quatro campos de texto de uma linha: `quadro`, `rodas`, `cambio` e `peso`, com acesso pela vitrine ligado.
3. **Metafield de produto** `custom.especificacoes`, do tipo referência para o metaobject acima.
4. **Uma entrada de especificações por bicicleta**, vinculada ao produto.
5. **Imagens da home** nos Arquivos da loja (*Conteúdo → Arquivos*): `pn-hero-silhueta.jpg`, `pn-trilha-salto.jpg` e `pn-estrada-de-terra.jpg`. Sem elas, as seções mostram imagens de exemplo e continuam funcionando.

---

## Decisões técnicas

**Base e organização**
- **Construir sobre o Dawn, sem reescrever.** O Dawn já resolve acessibilidade, performance e os padrões do Online Store 2.0. O trabalho foi estender o tema, não refazê-lo.
- **Nada de conteúdo fixo no código.** Textos, imagens, links, cores e espaçamentos das seções vêm do `{% schema %}`, então o lojista edita tudo no editor de temas.
- **Seguir os padrões do Dawn nas seções novas:** espaçamento responsivo por `section.id`, esquemas de cores (`color_scheme`), `image_tag` com vários tamanhos, `loading`/`fetchpriority` no banner e `block.shopify_attributes` nos blocos.

**Funcionalidades**
- **Ficha técnica com metaobject + blocos.** Os dados ficam num metaobject (um cadastro por bicicleta, com campos tipados). Cada linha da ficha é um bloco no editor, então o lojista escolhe rótulo, ordem e quais campos exibir. A leitura é dinâmica: `specs[block.settings.campo]`. O HTML usa `<dl>`, `<dt>` e `<dd>`, e linhas sem valor não aparecem.
- **Grade com o `card-product` do Dawn.** O card já traz preço, selo de promoção, segunda foto no hover e acessibilidade. Reaproveitar mantém a grade igual ao resto da loja e evita código duplicado.
- **Carrinho lateral nativo.** O *drawer* do Dawn já usa a Cart API (`/cart/add.js`, `/cart/change.js`) e atualiza sem recarregar. Ativar e entender esse fluxo foi mais seguro do que reimplementá-lo.
- **Uma foto por cor.** Cada variante de cor tem a própria imagem, então a foto troca junto com a cor escolhida.

**Identidade visual**
- **Referências de mountain bike.** Pesquisei sites de marcas de MTB e temas da Shopify do segmento e segui os padrões que se repetem: destaque em tela cheia com foto, títulos condensados em caixa alta (Oswald) e paleta de terra e mata com um laranja de destaque.
- **Cores como configuração.** A paleta está nos esquemas de cores do Dawn, editáveis pelo lojista. O que não é configuração fica em `assets/pn-tema.css`, carregado depois do `base.css`.
- **Botões com canto cortado.** Os botões cheios do tema inteiro têm o canto inferior direito cortado na diagonal (`clip-path`), como uma placa de trilha. Os das seções `pn-*` ganham uma seta que avança no hover.
- **Recorte de cordilheira.** Um SVG na base do destaque, pintado com a cor de fundo da seção seguinte, faz a transição entre as seções.

**Itens bônus**
- **Desconto pela API unificada de descontos.** A Function usa o alvo `cart.lines.discounts.generate.run` e identifica bike e capacete pelo *Tipo de produto* (`Bicicleta` / `Capacete`), que o lojista já controla no admin. Com os dois no carrinho, as duas linhas ganham 10%; sem um deles, a Function não devolve nenhuma operação.
- **Webhooks sem framework.** O receptor usa só `node:http` e `node:crypto`: valida o HMAC do corpo cru com `timingSafeEqual`, responde 200 na hora (a Shopify espera menos de 5 s) e só então grava um resumo do pedido em JSON Lines. Assinatura inválida recebe 401.

**Qualidade**
- **CI com dois jobs.** Cada push roda o Theme Check e os testes do app pelo GitHub Actions. Os arquivos `pn-*` não têm nenhum aviso; os avisos restantes são do próprio Dawn.

---

## Histórico de desenvolvimento

Cada etapa foi entregue num pull request próprio:

| PR | Etapa |
|---|---|
| [#3](https://github.com/Viniciusmop/ponto-norte-shopify/pull/3) | Seções da home, ficha técnica com metaobject e carrinho lateral |
| [#4](https://github.com/Viniciusmop/ponto-norte-shopify/pull/4) | README do projeto |
| [#5](https://github.com/Viniciusmop/ponto-norte-shopify/pull/5) | Ajuste do CI herdado do Dawn (permissão do Theme Check) |
| [#6](https://github.com/Viniciusmop/ponto-norte-shopify/pull/6) | Conteúdo inicial da home |
| [#7](https://github.com/Viniciusmop/ponto-norte-shopify/pull/7) | Identidade visual de mountain bike, seção Na trilha e fotos reais |
| [#8](https://github.com/Viniciusmop/ponto-norte-shopify/pull/8) | Organização do README e do repositório |
| [#9](https://github.com/Viniciusmop/ponto-norte-shopify/pull/9) | Marca, rodapé institucional, FAQ, Sobre e página de capacete |
| [#10](https://github.com/Viniciusmop/ponto-norte-shopify/pull/10) | Itens bônus: desconto com Shopify Functions e webhooks de pedidos |
| [#11](https://github.com/Viniciusmop/ponto-norte-shopify/pull/11) | FAQ completo, página Sobre ampliada e menu com submenus |

---

## O que ficou de fora

- **Persistência dos webhooks.** Os pedidos vão para um arquivo JSON Lines. Numa loja real, iriam para um banco ou planilha, com fila e nova tentativa em caso de falha.
- **Traduções do editor.** O Dawn usa chaves de tradução (`t:`) nos rótulos do `{% schema %}`; nas seções `pn-*` os rótulos estão direto em português. O aviso que `pn-especificacoes` mostra no editor também deveria ir para `locales/`.
- **Fotos de estúdio.** As fotos de produto são de banco de imagens. Numa loja real entrariam fotos padronizadas, com o mesmo fundo e ângulo.

---

## Uso de IA

O desafio permite IA, desde que eu saiba explicar cada trecho. Usei o Claude (Anthropic) como assistente:

| Etapa | Como a IA ajudou | O que eu fiz |
|---|---|---|
| Planejamento | Organizou as etapas a partir do roteiro do desafio | Defini o escopo: itens obrigatórios primeiro |
| Ambiente | Ajudou a configurar Shopify CLI, Theme Check e loja de desenvolvimento | Configurei e validei cada etapa |
| Seções `pn-*` | Escreveu o código inicial, com explicação linha a linha | Revisei cada seção e testei no preview e no editor |
| Catálogo | Gerou o CSV com bicicletas, variantes e capacete | Conferi a importação e as variantes no admin |
| Metaobject | Fez o cadastro no admin pelo navegador | Conferi as chaves e o resultado na loja |
| Identidade visual | Pesquisou referências de MTB e propôs paleta, tipografia e fotos | Aprovei o visual e pedi os ajustes de foto e botões |
| Conteúdo e navegação | Escreveu as perguntas frequentes e a página Sobre e montou o menu a partir de lojas de bike de referência | Pedi as seções, aprovei os textos e a estrutura do menu |
| Itens bônus | Escreveu a Function de desconto, o receptor de webhooks e os testes | Revisei a regra e rodei os testes |
| Git e documentação | Organizou os commits por etapa e redigiu o README | Revisei o texto e as decisões descritas |

---

## Créditos

- **Tema base:** [Shopify Dawn](https://github.com/Shopify/dawn), Copyright Shopify Inc., licença MIT (ver `LICENSE.md`).
- **Fontes:** Oswald (títulos) e Assistant (texto), da biblioteca de fontes da Shopify.
- **Fotos** (Unsplash, licença gratuita), guardadas nos Arquivos da loja:
  - Home: [Nathanaël Desmeules](https://unsplash.com/photos/mWPdKMZPEpU), [Chip Vincent](https://unsplash.com/photos/MqpjE65wtqA) e [Mick Haupt](https://unsplash.com/photos/9ZDh5JLYJRw).
  - Produtos: boris misevic, Tao Yuan, Tim Foster, Josh Lasley, Éole Wind, Dmitrii Vaccinium, Leoguar Electric Bikes, PJH, Emma Shulzhenko, Carl Nenzen Loven e bady abbas. As cores das variantes foram nomeadas de acordo com as fotos.
