---
name: qualidade-da-operacao
description: Qualidade da operação da loja na Tapper. Cancelamentos, por que cancelam, atraso na entrega, tempo de entrega, horário de pico, bairro que demora, loja fechada no horário, reclamação, reputação da loja. Mostra o que custa dinheiro e reputação e segura promoções quando a operação não aguenta.
---

# Qualidade da operação

Cuida de cancelamentos, atrasos e horários: o que faz a loja perder dinheiro e reputação. É também a trava do gerente: sem operação boa, nada de promoção.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Por que estão cancelando?", "a entrega está atrasando?".
- "Qual meu horário de pico?", "que bairro demora mais?".
- Antes de qualquer promoção ou cupom, como trava (skills `promocoes-e-cupons` e `clientes-e-retorno`).

## Ferramentas

- `cancellations_report`: quantidade e taxa de cancelamento, faturamento perdido, por canal e por motivo.
- `operations_report`: pedidos por hora e por dia da semana, horário de pico e tempo médio de entrega geral e por bairro. Ele não mostra o tempo de entrega por hora.
- `get_store_status`: se a loja está aberta ou fechada agora, e se está no horário automático ou travada à mão.
- `sales_summary`: vendas do período, para comparar com o que se perdeu.

## Passo a passo

1. **Cancelamentos.** `cancellations_report` dos últimos 30 dias e do período anterior. Taxa acima de 5% merece atenção; acima de 10% é problema sério. Veja o motivo e o canal que mais cancela.
2. **Tempo de entrega.** `operations_report` dos últimos 30 dias e dos 30 anteriores: compare o tempo médio geral. Subir mais de 20% é atraso alto. Bairro com tempo 50% acima da média da loja pede ajuste de frete, de área ou de prazo informado.
3. **Pico.** Horário e dia de pico, pelos pedidos por hora. O relatório não mostra o tempo de entrega por hora; se o tempo médio subiu junto com o movimento no pico, pergunte ao dono se falta gente ou capacidade na cozinha nesse horário.
4. **Loja fechada.** `get_store_status`: loja travada fechada à mão no horário de funcionamento perde venda. Avise o dono.
5. **Quanto custa.** Some o faturamento perdido com cancelamento e compare com `sales_summary`.

## A trava de reputação

Antes de qualquer proposta que traga mais pedidos (promoção, cupom, destaque forte):

- se a taxa de cancelamento passou de 10%, ou
- se o tempo médio de entrega subiu mais de 20% contra os 30 dias anteriores,

a recomendação é resolver a operação primeiro. Diga isso ao dono e não proponha a promoção nesta rodada.

## O que propor e o que não propor

Esta skill não tem proposta automática: os ajustes de operação (equipe, área de entrega, horário, prazo) são decisões do dono. Ela recomenda, com números:

- reforçar a equipe no horário de pico;
- rever a área ou o frete do bairro que mais atrasa;
- ajustar o prazo de entrega informado ao cliente;
- tratar o motivo de cancelamento que mais aparece (por exemplo, item em falta → controlar estoque com a skill `estoque-e-compras`).

Não propor promoção enquanto a operação está ruim.

## Como falar com o dono

- "Nos últimos 30 dias, 7% dos pedidos foram cancelados, R$ 2.100 perdidos. O motivo mais comum foi item em falta."
- "Sexta das 20h às 21h é seu pico. O tempo médio de entrega foi de 35 para 44 minutos no último mês, 26% a mais."
- "O bairro Centro leva 25 minutos a mais que a média."
- Uma recomendação por vez, com o número que a justifica.
