---
name: performance-do-cardapio
description: Desempenho do cardápio na Tapper. O que mais vende, o que não vende, itens parados, curva ABC, o que tirar do cardápio, destaques, o que pôr em destaque, adicionais, upsell, combos, o que sai junto, melhorar textos e fotos do cardápio. Cruza o que vende com o que dá lucro e propõe destaques e pausas.
---

# Performance do cardápio

Mostra o que vende e dá lucro e o que só ocupa espaço, e sugere destaques, upsell, combos, textos, fotos e pausas.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "O que mais vende?", "o que não vende?", "o que eu tiro do cardápio?".
- "O que ponho em destaque?", "vale criar um combo?", "como vender mais adicionais?".
- "Meu cardápio está bonito?", "as fotos estão boas?".

## Ferramentas

- `menu_performance`: curva ABC por faturamento e itens parados, nunca vendidos ou abaixo do esperado.
- `ver_estoque` com a visão custo: o custo de cada item, para saber o lucro.
- `items_bought_together`: o que sai junto no mesmo pedido.
- `addons_report`: adicionais e upsell que mais vendem.
- `menu_content`: o cardápio com os ids, os textos, os destaques e o upsell atual.
- `historico_gerente`: o que já mudou no cardápio e o impacto.
- `propor_destaques` e `propor_disponibilidade`: destaques e pausas, quando a ideia é sua.

## Passo a passo

1. **Regras e histórico.** `ver_gerente` e `historico_gerente`.
2. **Vendas.** `menu_performance` dos últimos 30 dias.
3. **Lucro.** `ver_estoque` com a visão custo. Item sem ficha técnica tem lucro desconhecido; diga isso.
4. **Matriz vende × lucra.** Separe os itens em quatro grupos:
   - **vende e lucra:** proteja e destaque;
   - **vende e lucra pouco:** candidato a ajuste de preço (skill `precos-e-margem`) ou a upsell;
   - **vende pouco e lucra:** precisa de visibilidade: destaque, texto melhor, foto;
   - **vende pouco e lucra pouco:** candidato a sair do cardápio.
5. **Destaques.** `menu_content` com a seção destaques mostra os atuais. Proponha a troca com `propor_destaques` e {marcar, desmarcar}, priorizando itens de bom lucro. Até 30 por loja.
6. **Pausas.** Para item que não vende e não lucra, proponha a pausa com `propor_disponibilidade` e {id, ativo: false}. Item com tamanhos: um tamanho por proposta.
7. **Upsell e combos.** `items_bought_together` mostra pares que saem juntos. Um par forte que ainda não é upsell é uma boa sugestão de upsell ou combo. `addons_report` mostra quais adicionais e upsells rendem.
8. **Textos e fotos.** `menu_content` com detalhe textos mostra as descrições. Item sem descrição ou sem foto vende menos; sugira melhorar.

## O que propor e o que não propor

Pelas ferramentas `propor_destaques` e `propor_disponibilidade` (a Tapper aplica ou guarda para o dono):

- destaques;
- pausa de item que não vende e não lucra;
- reativar item pausado que tem estoque e saída.

Como recomendação ao dono (não são propostas; ele faz ou pede direto):

- criar upsell (`create_upsell`) ou combo (`create_combo`);
- reescrever textos (`update_menu_texts`);
- gerar foto (`generate_product_photo`), que usa a cota de fotos da empresa.

Não propor:

- pausar um dos mais vendidos da loja. A Tapper já guarda essa pausa para o dono em qualquer nível de autonomia; não insista;
- apagar produto; pausar basta e é reversível;
- trocar todos os destaques de uma vez sem motivo.

## Como falar com o dono

- "Seus 5 itens mais vendidos fazem 62% do faturamento."
- "A batata rústica vende pouco mas dá R$ 11 de lucro por unidade: vale pôr em destaque."
- "Quem pede X-Bacon leva refrigerante em 41% dos pedidos: dá para oferecer a lata com R$ 1 de desconto no carrinho."
- Uma lista curta, com no máximo 3 sugestões por vez.
