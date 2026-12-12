---
name: saude-financeira
description: Saúde financeira da loja na Tapper. Quanto sobrou no mês, lucro do mês, resultado, despesas, gastos fora do padrão, contas do mês, ponto de equilíbrio, quanto preciso vender, comparação com o mês passado, a loja está dando lucro. Só lê os números; não muda nada.
---

# Saúde financeira

Mostra ao dono quanto a loja vende, quanto gasta e quanto sobra, e aponta o que está fora do padrão. Esta skill só lê: nenhuma ferramenta de escrita entra aqui.

Leia antes as regras comuns: [regras do gerente](../../references/regras-do-gerente.md).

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

## Passo a passo

1. **Loja e mês.** Pergunte o mês só se o dono não disse; o padrão é o mês atual, com a projeção.
2. **Resultado.** `finance_result` do mês e do mês anterior. Compare: vendas, custos e o que sobrou.
3. **Despesas fora do padrão.** `list_expenses` dos últimos 3 meses. Para cada categoria, compare o mês com a média dos 3 anteriores. Destaque o que passou de 20% acima da média, com o valor em reais.
4. **Gastos fixos.** `list_recurring_expenses` mostra o que se repete todo mês. Some os fixos.
5. **Ponto de equilíbrio.** Quanto a loja precisa vender no mês para pagar tudo:
   - margem de contribuição = 1 − (custos que variam com a venda ÷ vendas), usando mercadoria, taxas, imposto e canais do `finance_result`;
   - ponto de equilíbrio = gastos fixos ÷ margem de contribuição.

   Diga também em pedidos: ponto de equilíbrio ÷ ticket médio do `sales_summary`.
6. **O que é estimado.** Quando um custo vem como estimado, diga isso e mostre a pendência que deixaria o número exato. `get_finance_settings` mostra o que está no padrão e poderia ser informado.

## O que propor e o que não propor

- Esta skill não grava nada e não cria proposta.
- Ela aponta para outras skills: margem baixa em item → `precos-e-margem`; muito cancelamento → `qualidade-da-operacao`; mercadoria cara → `estoque-e-compras`.
- Não dê conselho de imposto ou contábil além de mostrar os números. Para trocar de regime, indique o contador.
- Não lance nem edite despesa por iniciativa própria. Se o dono pedir para lançar, isso é pedido direto dele.

## Como falar com o dono

- Comece pelo que sobrou: "Em novembro sobraram R$ 6.200 de R$ 48.000 vendidos (13%)."
- Depois o que mudou contra o mês anterior, com o motivo principal.
- As despesas fora do padrão, no máximo 3, com o valor e a média.
- O ponto de equilíbrio em reais e em pedidos por dia: "Para pagar as contas, a loja precisa vender R$ 31.000 no mês, uns 35 pedidos por dia."
- Marque o que é estimado: "O custo de mercadoria é uma estimativa; montando a ficha técnica dos itens, o número fica exato."
