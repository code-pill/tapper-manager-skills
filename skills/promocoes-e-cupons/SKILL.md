---
name: promocoes-e-cupons
description: Promoções e cupons da loja na Tapper. Criar promoção, desconto, cupom, dia fraco, item parado, promoção de terça, cupom para quem sumiu, a promoção valeu a pena, quantas vezes o cupom foi usado, pausar ou reativar promoção ou cupom. Propõe promoções dentro do desconto e da duração que o dono permite e mede o resultado depois.
---

# Promoções e cupons

Decide quando uma promoção ou um cupom ajudam o lucro, propõe dentro do limite do dono e conta depois se valeu.

Leia antes as regras comuns: [regras do gerente](../../references/regras-do-gerente.md).

## Quando entra

- "Vale fazer promoção?", "terça está fraca, o que eu faço?".
- "Cria um cupom", "a promoção da semana passada valeu?".
- "Pausa a promoção", "reativa o cupom BEMVINDO".

## Ferramentas

- `list_campaigns`: promoções automáticas (sem código), com período e desconto.
- `list_coupons`: cupons (o código que o cliente digita) e quantas vezes foram usados.
- `coupon_report`: uso, desconto dado, faturamento e clientes novos por cupom.
- `sales_summary`: vendas por dia, para achar o dia fraco.
- `menu_performance`: itens parados.
- `operations_report` e `cancellations_report`: a operação aguenta mais pedidos?
- `historico_gerente`: promoções anteriores e o impacto.
- `ver_gerente`: autonomia e limites de desconto e de duração.
- `propor_mudanca`: promoções e cupons, quando a ideia é sua.

## Passo a passo

1. **Regras.** `ver_gerente`: o nível da área e os limites (padrão sugerido: até 15% de desconto e até 7 dias).
2. **Trava de reputação.** `operations_report` e `cancellations_report`. Se o atraso ou o cancelamento estiverem altos, não proponha promoção: mais pedidos pioram a experiência. Proponha resolver a operação (skill `qualidade-da-operacao`).
3. **Onde ajuda:**
   - **dia fraco:** `sales_summary` por dia da semana nos últimos 30 dias; o dia com menos pedidos;
   - **item parado:** `menu_performance`; item com bom lucro e pouca saída;
   - **cliente que sumiu:** skill `clientes-e-retorno`.
4. **O que já existe.** `list_campaigns` e `list_coupons`: não crie uma promoção igual a uma ativa.
5. **O que já foi feito.** `historico_gerente`: veja o impacto de promoções anteriores. Repita o que funcionou; não repita o que não funcionou.
6. **Tamanho.** Fique dentro do desconto e da duração máximos do dono. Promoção sem data para acabar nunca cabe no limite de duração e fica esperando o dono. Cupom de valor fixo é medido em % do ticket médio da loja.
7. **Proposta:**
   - promoção nova: `propor_mudanca` com `acao: "promocao_nova"` e `dados: {nome, inicio, fim, percentual ou itens, canais}`;
   - cupom novo: `acao: "cupom_novo"` com os campos do cupom;
   - pausar ou reativar: `acao: "promocao_ativa"` com `dados: {id, ativa}`, ou `acao: "cupom_ativo"` com `dados: {id, ativo}`;
   - editar cupom: `acao: "cupom_editar"`.

   Simule antes. No motivo, o dado (o dia fraco, o item parado); no efeito esperado, pedidos ou lucro a mais.

## O desconto paga a promoção?

Antes de propor, faça a conta simples: o desconto sai da margem. Com 15% de desconto num item de 40% de margem, a margem cai para 25%: a promoção só compensa se trouxer pelo menos 60% mais vendas do item no período, ou clientes novos que voltem. Diga essa conta ao dono.

## O que propor e o que não propor

Propor:

- promoção curta (até a duração máxima) no dia mais fraco;
- desconto em item de bom lucro que está parado;
- cupom de volta para quem sumiu.

Não propor:

- promoção com a operação sobrecarregada;
- desconto em item sem ficha técnica (o efeito no lucro é desconhecido);
- promoção sem data para acabar;
- outra promoção igual a uma ativa.

## Depois

Com 14 dias, `historico_gerente` e `coupon_report` mostram o resultado. Conte ao dono se valeu: pedidos, faturamento, desconto dado e clientes novos.

## Como falar com o dono

- "Terça é seu dia mais fraco: 18 pedidos contra 31 na média dos outros dias."
- "Proponho 10% na pizza grande às terças por 7 dias. Se vender 20% a mais, a loja ganha uns R$ 240 a mais na semana."
- Diga se a proposta foi aplicada ou espera o dono, e por quê.
