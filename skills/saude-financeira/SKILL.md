---
name: saude-financeira
description: Saúde financeira da loja na Tapper. Quanto sobrou no mês, lucro do mês, resultado, despesas, gastos fora do padrão, contas do mês, ponto de equilíbrio, quanto preciso vender, comparação com o mês passado, a loja está dando lucro, perdas de estoque, quanto do faturamento entra no imposto, lucro estimado com o CMV na meta. Lê os números; só grava o que o dono informa sobre o imposto.
---

# Saúde financeira

Mostra ao dono quanto a loja vende, quanto gasta e quanto sobra, e aponta o que está fora do padrão. Esta skill lê; a única escrita é a base do imposto que o dono informar.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Quanto sobrou este mês?", "a loja está dando lucro?", "por que o lucro caiu?".
- "Quais despesas subiram?", "quanto preciso vender para pagar as contas?".
- Na revisão semanal do `gerente-da-loja`, como parte dos números.

## Ferramentas

- `finance_result`: vendas, cada custo com a origem (calculado, informado ou estimado), quanto sobrou, a projeção do mês em curso e as pendências.
- `list_expenses`: gastos lançados no mês, com categoria e situação.
- `list_recurring_expenses`: gastos fixos e médios que se repetem.
- `get_finance_settings`: regime, taxas por forma de pagamento, imposto, custos dos canais e a estimativa de mercadoria.
- `sales_summary`: faturamento, pedidos e ticket médio do período.
- `ver_margem` com a visão metas: a meta de CMV de cada canal e o lucro estimado da loja com o CMV na meta.
- `update_finance_settings` na seção imposto: grava quanto do faturamento entra no imposto, quando o dono responde.

## Passo a passo

1. **Loja e mês.** Pergunte o mês só se o dono não disse; o padrão é o mês atual, com a projeção.
2. **Resultado.** `finance_result` do mês e do mês anterior. Compare: vendas, custos e o que sobrou.
3. **Despesas fora do padrão.** `list_expenses` dos últimos 3 meses. Para cada categoria, compare o mês com a média dos 3 anteriores. Destaque o que passou de 20% acima da média, com o valor em reais.
4. **Gastos fixos.** `list_recurring_expenses` mostra o que se repete todo mês. Some os fixos.
5. **Ponto de equilíbrio.** Quanto a loja precisa vender no mês para pagar tudo:
   - margem de contribuição = 1 − (custos que variam com a venda ÷ vendas), usando mercadoria, taxas, imposto e canais do `finance_result`;
   - ponto de equilíbrio = gastos fixos ÷ margem de contribuição.

   Diga também em pedidos: ponto de equilíbrio ÷ ticket médio do `sales_summary`.
6. **Mercadoria e perdas.** Quando a loja tem fichas técnicas, a mercadoria do `finance_result` vem calculada pelo custo de cada prato vendido. As perdas e ajustes de estoque aparecem numa linha própria. As compras de mercadoria do mês aparecem à parte e não somam no resultado: o que conta é o que foi vendido, não o que foi comprado. A pendência de cobertura diz quanto das vendas tem custo definido.
7. **Base do imposto.** Quando o `finance_result` traz a pendência que diz quanto das vendas teve nota emitida pela Tapper, explique as três situações e pergunte qual é a do dono. Grave sempre os dois campos, para não sobrar valor antigo:
   - **tudo pela Tapper:** o imposto conta só as notas emitidas pela Tapper (somar_notas_da_tapper = true e percentual_do_faturamento_no_imposto = 0);
   - **parte pela Tapper, parte com o contador:** as notas da Tapper mais uma parte do resto (somar_notas_da_tapper = true e percentual_do_faturamento_no_imposto com a parte do resto);
   - **só com o contador:** quanto do faturamento ele declara (somar_notas_da_tapper = false e percentual_do_faturamento_no_imposto, de 0 a 100).

   Grave a resposta com `update_finance_settings`, seção imposto. Simule antes e mostre o que muda. Fale em "quanto do faturamento entra no imposto", sem julgamento: a escolha é do dono e do contador.
8. **Lucro estimado.** `ver_margem` com a visão metas mostra o lucro estimado da loja com o CMV dentro da meta. Se vier o aviso de que nem com CMV de 35% a loja fecha no lucro, diga que o caminho é volume de vendas ou custo fixo, não os pratos.
9. **O que é estimado.** Quando um custo vem como estimado, diga isso e mostre a pendência que deixaria o número exato. `get_finance_settings` mostra o que está no padrão e poderia ser informado.

## O que propor e o que não propor

- Esta skill não cria proposta. A única gravação é a base do imposto, com a resposta do dono.
- Ela aponta para outras skills: CMV acima da meta ou prato com prejuízo → `precos-e-margem`; muito cancelamento → `qualidade-da-operacao`; mercadoria cara → `estoque-e-compras`.
- Não dê conselho de imposto ou contábil além de mostrar os números. Para trocar de regime, indique o contador. O conector não emite guia nem paga imposto.
- Não lance nem edite despesa por iniciativa própria. Se o dono pedir para lançar, isso é pedido direto dele.

## Como falar com o dono

- Comece pelo que sobrou: "Em novembro sobraram R$ 6.200 de R$ 48.000 vendidos (13%)."
- Depois o que mudou contra o mês anterior, com o motivo principal.
- As despesas fora do padrão, no máximo 3, com o valor e a média.
- O ponto de equilíbrio em reais e em pedidos por dia: "Para pagar as contas, a loja precisa vender R$ 31.000 no mês, uns 35 pedidos por dia."
- Marque o que é estimado: "O custo de mercadoria é uma estimativa; montando a ficha técnica dos itens, o número fica exato."
