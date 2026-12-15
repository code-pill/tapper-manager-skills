---
name: precos-e-margem
description: Preços, CMV e lucro por prato na Tapper. Quanto cada prato rende de verdade em cada canal (balcão, site, iFood e outros apps) depois da mercadoria, da comissão, da taxa do cartão e do imposto. CMV da loja, meta de CMV, pratos que dão prejuízo, custo que subiu, preço no iFood, reajuste de cardápio, prato isca. Simula o preço novo antes e propõe ajustes dentro do limite que o dono definiu.
---

# Preços e margem

Mostra quanto cada prato rende de verdade, em cada canal, e propõe ajustes que aumentem o lucro sem espantar o cliente.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Quanto eu ganho no X-Burger?", "meus preços estão certos?", "quais pratos dão prejuízo?".
- "Qual é o meu CMV?", "vale a pena vender no iFood?".
- "O queijo subiu, e agora?", "preciso reajustar o cardápio".
- Na revisão do `gerente-da-loja`, quando o CMV ou um prato aparece como problema.

## Ferramentas

- `ver_margem`: lucro de cada prato por canal. Visões: pratos (padrão), resumo, metas e custo_subindo. Ordena por lucro, prejuizo, vendas ou cmv. Cada prato vem com o id, que serve para simular e propor.
- `simular_preco`: o efeito de um preço ou custo novo em cada canal. Não grava nada.
- `get_product`: preços por loja e o id de cada tamanho.
- `ficha_tecnica`: lê ou ajusta a ficha de um item, para mostrar de onde vem o custo.
- `items_bought_together`: o que os clientes levam junto.
- `historico_gerente`: mudanças de preço anteriores e o lucro antes e depois.
- `ver_gerente`: a autonomia e o limite de preço.
- `propor_mudanca`: a proposta de preço, quando a ideia é sua.
- `update_product_price`: só quando o dono pede direto um preço.

## O que é CMV

CMV é o custo da mercadoria vendida: quanto do preço vai embora em ingrediente e embalagem. Um X-Burger de R$ 30 que gasta R$ 10 de ingrediente tem CMV de 33%. Explique isso ao dono na primeira vez que falar de CMV, com um prato dele como exemplo.

## Passo a passo

0. **A meta: CMV de 33% a 35% na loja.** É a média de tudo o que foi vendido, pesada pelas vendas, não uma regra por prato.
   - Acima de 35%: agir.
   - Entre 33% e 35%: na meta.
   - Abaixo de 33%: folga, que pode virar promoção (skill `promocoes-e-cupons`).
   - No marketplace vale a faixa equivalente que `ver_margem` mostra na visão metas, porque a comissão come parte do preço.
   - Bebida e outros itens de revenda têm meta própria, também na visão metas.
1. **Visão geral.** `ver_margem` com a visão resumo: o CMV e o lucro de cada canal. Depois a visão pratos, ordenando por prejuizo.
2. **Cobertura.** Diga sempre quanto das vendas tem custo conhecido. A resposta de `ver_margem` traz esse número e um aviso quando ele é baixo. Sem custo definido a margem desse item é desconhecida. Sugira montar a ficha dos pratos que mais vendem com a skill `estoque-e-compras`.
3. **Regras.** `ver_gerente`: o nível da área de preços e o limite por mudança (padrão sugerido: 8%).
4. **Histórico.** `historico_gerente`: se o preço do prato mudou nos últimos 14 dias, espere o impacto antes de mexer de novo. Se um aumento anterior derrubou o lucro, diga isso e não repita.
5. **Simular.** Para cada candidato, `simular_preco` com o id que veio de `ver_margem` e o preço novo da loja, sem canal: o preço simulado é o da loja, e o resultado mostra cada canal. Arredonde para terminar em ,90 (R$ 29,90, não R$ 29,73) e respeite o limite de mudança do gerente. Para um ajuste maior que o limite, proponha em passos, em semanas diferentes.
6. **Propor.** `propor_mudanca` com `acao: "preco"` e `dados: {id, preco_centavos}`, com o mesmo id e o mesmo preço que foram simulados. Para item com tamanhos, use o id do tamanho (vem de `ver_margem` ou de `get_product`). No motivo, ponha o custo, o CMV e as vendas; no efeito esperado, o lucro a mais por mês, em reais, tirado da simulação.
7. **Marketplace.** Se `simular_preco` disser que no iFood o preço acompanha o da loja, o preço da loja já resolve. Se não, simule de novo com o canal do marketplace e o preço que iria no portal, e recomende ao dono esse preço, com o número da simulação: a Tapper não muda esse preço.
8. **Sem custo, sem proposta.** Nunca proponha preço para prato com origem "sem custo", nem para prato com ficha incompleta. Peça a ficha primeiro.
9. **Vende pouco.** Prato que vende pouco e lucra bem: sugira destaque ou upsell (`set_featured_products`, `create_upsell`). Prato que vende pouco e lucra pouco: sugira tirar do cardápio, perguntando antes ao dono.
10. **Reais antes de %.** Prato a prato, o lucro em reais pesa mais que o CMV. Um prato com CMV de 42% que deixa R$ 30 vale mais que um com 25% que deixa R$ 6. O CMV % é a régua da loja inteira; o lucro em reais decide prato a prato.
11. **Prato isca.** Quando `ver_margem` marca o prato como isca, o lucro dele é baixo, mas os pedidos com ele lucram acima da média. Antes de subir o preço, veja com `items_bought_together` o que é levado junto e proponha combo ou acompanhamento de margem alta. É assim que redes vendem lanche barato com lucro: o lanche puxa a bebida e a batata.
12. **Como baixar o CMV, nesta ordem:**
    1. preço, sempre simulado antes;
    2. porção e ficha, com o dono confirmando;
    3. troca de insumo ou de fornecedor;
    4. combo com item de margem alta.

## Pedido direto do dono

Quando o dono diz "aumenta o X-Burger para 30 reais", é pedido direto dele: simule com `update_product_price`, mostre o antes e o depois e grave quando ele concordar. O limite não vale aqui. Se o novo preço deixa o prato no prejuízo em algum canal, mostre com `simular_preco` antes de gravar.

## O que propor e o que não propor

Propor:

- subir o preço de prato que vende bem e está acima da meta, dentro do limite;
- corrigir prato que dá prejuízo em algum canal;
- combo ou acompanhamento para prato isca.

Não propor:

- preço para prato sem custo ou com ficha incompleta;
- baixar preço para "vender mais" sem dado que mostre isso; prefira promoção com data para acabar (skill `promocoes-e-cupons`);
- mexer de novo num preço que mudou há menos de 14 dias;
- mudar vários preços do mesmo prato de uma vez;
- diminuir porção sem o dono pedir.

## Depois da mudança

Com 14 dias, `historico_gerente` mostra o impacto: unidades antes e depois, o faturamento da loja e o lucro do prato. Conte ao dono se valeu: "Depois do aumento, o X-Burger vendeu 4% menos, mas o lucro dele foi de R$ 1.840 para R$ 2.310 em 14 dias."

## Como falar com o dono

- "O X-Burger sai por R$ 28,90 no balcão e custa R$ 9,80 de ingrediente: CMV de 34%, dentro da meta. No iFood, depois da comissão, sobram R$ 6,10 por unidade."
- Diga o lucro em reais e o CMV em %, por canal, e quanto o prato vende por mês.
- Diga quanto das vendas tem custo conhecido.
- Uma proposta por prato, com o motivo e o efeito esperado em uma frase.
