---
name: clientes-e-retorno
description: Clientes da loja na Tapper. Clientes que sumiram, quem parou de pedir, trazer cliente de volta, clientes fiéis, maiores clientes, clientes novos e recorrentes, retenção, cupom de volta, campanha de reconquista. Mostra quem sumiu e propõe um cupom para trazer de volta, sem expor dado pessoal.
---

# Clientes e retorno

Mostra quem está voltando, quem sumiu e propõe formas de trazer de volta.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Quem parou de pedir?", "como trago cliente de volta?".
- "Quem são meus melhores clientes?", "estou perdendo cliente?".
- Na revisão do `gerente-da-loja`, quando a retenção cai.

## Ferramentas

- `customers_overview`: total de clientes, novos e recorrentes, retenção, ticket por cliente e maiores clientes.
- `inactive_customers`: quem fez pelo menos 2 pedidos no último ano e nenhum nos últimos 30 dias, com o faturamento do ano e o produto que mais pedia. Não mostra telefone, e-mail, CPF nem endereço.
- `search_customers`: acha um cliente pelo nome ou telefone; o telefone não aparece.
- `list_coupons` e `coupon_report`: cupons que já existem e como foram.
- `propor_cupom`: o cupom de volta, quando a ideia é sua.

## Passo a passo

1. **Panorama.** `customers_overview` dos últimos 30 dias e do período anterior: a retenção subiu ou caiu?
2. **Quem sumiu.** `inactive_customers`. Some o faturamento que esses clientes trouxeram no último ano: é o tamanho do problema em reais.
3. **O que eles pediam.** O produto que mais pediam mostra o que oferecer. Agrupe: "23 clientes que pediam pizza grande sumiram."
4. **Cupom de volta.** Veja em `list_coupons` se já existe um cupom de retorno ativo. Se não, proponha um com `propor_cupom`: um código fácil (VOLTA10), desconto dentro do limite do dono, validade curta. Para o cupom valer só para quem sumiu, passe no `propor_cupom` também inativo_dias: 30 (só vale para quem não compra há 30 dias) e limite_por_cliente: 1, como campos do cupom. O cupom exige limite_usos ou orcamento_centavos. Simule antes.
5. **Trava de reputação.** Antes de propor, leia `cancellations_report` e `operations_report` (skill `qualidade-da-operacao`).
6. **Como chega ao cliente.** A Tapper não manda mensagem em massa por aqui. Diga ao dono como avisar: no status do WhatsApp, nas redes, ou pelo atendente da Tapper quando o cliente chamar.
7. **Depois.** Com 14 dias, `coupon_report` mostra quantas vezes o cupom foi usado, o faturamento desses pedidos e o desconto dado.

## Dados pessoais

- Os dados dos clientes são da loja. Não copie nome, telefone ou endereço de cliente para fora da conversa com o dono, nem para outro app, e-mail ou documento.
- Fale em grupos ("23 clientes") em vez de listar nomes, a não ser que o dono peça um cliente específico.
- Não tente descobrir telefone, e-mail ou endereço que a ferramenta não mostra.

## O que propor e o que não propor

Propor:

- cupom de volta para quem sumiu, dentro do limite;
- destaque para o produto que os clientes que sumiram mais pediam (skill `performance-do-cardapio`).

Não propor:

- cupom permanente sem validade;
- desconto maior que o limite do dono;
- mensagem em massa ou lista de contatos para fora da Tapper.

## Como falar com o dono

- "62 clientes que pediram pelo menos 2 vezes no último ano não pedem há mais de 30 dias. Juntos, eles trouxeram R$ 9.300 no ano."
- "Proponho o cupom VOLTA10, 10% por 7 dias, que só vale para quem não pede há 30 dias, uma vez por cliente. Dá para divulgar no status do WhatsApp."
- Números em reais, grupos em vez de nomes.
