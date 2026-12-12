---
name: estoque-e-compras
description: Estoque da loja na Tapper. Montar o estoque, ficha técnica, revenda, o que está acabando, o que comprar, lançar compra, contagem de estoque, perda, vencido, estragado, saldo não bate, custo dos itens. Ajuda a montar o estoque por revenda ou ficha técnica, propõe contagens e perdas e mostra o que comprar.
---

# Estoque e compras

Ajuda a montar o estoque, mostra o que está acabando e o que comprar, e cuida de contagens e perdas.

Leia antes as regras comuns: [regras do gerente](../../references/regras-do-gerente.md).

## Quando entra

- "Quero controlar meu estoque", "como monto a ficha técnica?".
- "O que está acabando?", "o que eu compro esta semana?".
- "Chegou a compra do queijo", "joguei fora 2 kg de presunto", "o estoque não bate".

## Ferramentas

- `ver_estoque`: saldo, acabando, custo, lançamentos e histórico de um item.
- `item_estoque`: cria ou edita um item do estoque (o que se compra e se conta).
- `ficha_tecnica`: o que cada venda gasta do estoque; modos ficha, revenda e desligado.
- `lancar_compra`: entrada de compra; atualiza saldo e custo médio.
- `lancar_contagem`: o saldo passa a ser o contado.
- `lancar_perda`: tira do saldo o que venceu, estragou ou foi para uso interno.
- `propor_mudanca`: contagem e perda, quando a ideia é sua.

## Revenda ou ficha técnica

- **Revenda:** o que é comprado pronto e vendido como veio (lata de refrigerante, água, cerveja, doce embalado). O próprio produto do cardápio é o item do estoque. Use `ficha_tecnica` no modo revenda; não crie um item separado.
- **Ficha:** o que é montado ou preparado na hora (lanche, pizza, prato, suco natural). Cada linha da ficha gasta um item do estoque (pão, carne, queijo).

Item do estoque é o que se compra e se conta. Ingrediente é o que aparece no cardápio para o cliente tirar ou trocar.

## Passo a passo para montar

1. Comece pelos itens que mais vendem (`menu_performance`): eles fazem a maior parte do custo.
2. Para cada produto, sugira revenda ou ficha e mostre ao dono.
3. Ficha: leia com `ficha_tecnica`, monte a partir dos ingredientes do produto, proponha quantidades típicas se o dono não souber, simule, mostre o custo e grave quando o dono concordar.
4. Itens que ainda não existem: crie com `item_estoque`, simulando antes.

Montar o estoque é trabalho junto com o dono: cada gravação aqui é pedido dele, com a simulação mostrada antes.

## O que comprar

1. `ver_estoque` com a visão acabando: itens esgotados ou abaixo do mínimo e o que faltou.
2. `ver_estoque` com a visão historico de um item mostra o ritmo de consumo; estime para quantos dias o saldo dá.
3. Monte a lista de compras com a quantidade para a próxima semana. Não lance a compra: compra é lançada quando chega, e é pedido do dono.

## Compra, contagem e perda

- **Compra** (`lancar_compra`): é pedido do dono, quando a mercadoria chega. Simule e grave depois que ele concordar. Não existe proposta de compra.
- **Contagem:**
  - o dono diz o que contou → pedido direto: `lancar_contagem`, simulando antes;
  - você acha que o saldo não bate (venda sem baixa, saldo negativo) → proponha a contagem com `propor_mudanca`, `acao: "contagem"` e `dados: {itens}`.
- **Perda:**
  - o dono conta que algo estragou → pedido direto: `lancar_perda`, simulando antes;
  - você deduz uma perda (por exemplo, item vencido pela data) → `propor_mudanca` com `acao: "perda"` e `dados: {motivo, itens}`.
- Se a perda deixar o saldo negativo, sugira uma contagem.

## O que propor e o que não propor

Propor:

- contagem de itens com saldo negativo ou que não batem com a venda;
- perda de item que venceu.

Não propor:

- compra (é do dono);
- mudar a ficha técnica sem o dono ver as quantidades.

## Como falar com o dono

- "O queijo muçarela dá para mais 2 dias no ritmo atual. Na semana passada vocês gastaram 18 kg."
- "Lista de compras para a semana: muçarela 20 kg, calabresa 8 kg, lata de Coca 4 fardos."
- Diga o valor do que foi perdido: "As perdas de novembro somaram R$ 420; a maior foi presunto vencido."
