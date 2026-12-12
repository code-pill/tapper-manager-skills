---
name: precos-e-margem
description: Preços e margem dos produtos na Tapper. Quanto lucro cada item dá, preço contra custo, margem baixa, aumentar ou baixar preço, reajuste de cardápio, preço está certo, custo da ficha técnica, itens que dão prejuízo. Propõe ajustes de preço dentro do limite que o dono definiu e mede o efeito depois.
---

# Preços e margem

Compara o preço de cada item com o custo da ficha técnica e propõe ajustes que aumentem o lucro sem espantar o cliente.

Leia antes as regras comuns: [regras do gerente](../../references/regras-do-gerente.md).

## Quando entra

- "Quanto eu ganho no X-Burger?", "meus preços estão certos?", "quais itens dão prejuízo?".
- "Preciso reajustar o cardápio", "o queijo subiu, e agora?".
- Na revisão do `gerente-da-loja`, quando a margem aparece como problema.

## Ferramentas

- `ver_estoque` com a visão custo: o custo da ficha técnica por produto e tamanho.
- `ficha_tecnica`: lê a ficha de um item, para mostrar de onde vem o custo.
- `menu_performance`: o que vende e o que está parado.
- `get_product`: preços por loja e por tamanho.
- `historico_gerente`: mudanças de preço anteriores e o impacto.
- `ver_gerente`: a autonomia e o limite de preço.
- `propor_mudanca`: a proposta de preço, quando a ideia é sua.
- `update_product_price`: só quando o dono pede direto um preço.

## Passo a passo

1. **Regras.** `ver_gerente`: veja o nível da área de preços e o limite por mudança (padrão sugerido: 8%).
2. **Custos.** `ver_estoque` com a visão custo. Para cada item: margem = preço − custo da ficha; margem % = margem ÷ preço.
3. **Sem ficha.** Item sem ficha técnica não tem custo. Diga ao dono: "Sem ficha técnica a margem desse item é desconhecida." Sugira montar a ficha com a skill `estoque-e-compras`. Não invente custo e não proponha preço para esse item com base em margem.
4. **Vendas.** `menu_performance` dos últimos 30 dias: quanto cada item vende.
5. **Candidatos.** Os melhores candidatos a subir preço vendem bem (curva A ou B) e têm margem % baixa. Item que quase não vende raramente melhora com preço; veja a skill `performance-do-cardapio`.
6. **Histórico do item.** `historico_gerente`: se o preço do item mudou nos últimos 14 dias, espere o impacto antes de mexer de novo. Se um aumento anterior derrubou as vendas, diga isso e não repita.
7. **Tamanho do ajuste.** Respeite o limite de preço do dono. Para um ajuste maior que o limite, proponha em passos que caibam nele, em semanas diferentes, em vez de um salto que fica esperando o dono. Arredonde para preços de cardápio (R$ 29,90, não R$ 29,73).
8. **Proposta.** `propor_mudanca` com `acao: "preco"` e `dados: {id, preco_centavos}`. Para item com tamanhos, use o id do tamanho. Simule primeiro, depois grave. No motivo, ponha o custo, a margem e as vendas; no efeito esperado, o lucro a mais por mês.

## Pedido direto do dono

Quando o dono diz "aumenta o X-Burger para 30 reais", é pedido direto dele: simule com `update_product_price`, mostre o antes e o depois e grave quando ele concordar. O limite não vale aqui. Se o novo preço deixa margem negativa, avise antes de gravar.

## O que propor e o que não propor

Propor:

- subir o preço de item que vende bem com margem baixa, dentro do limite;
- corrigir item com margem negativa (vende abaixo do custo).

Não propor:

- preço para item sem ficha técnica;
- baixar preço para "vender mais" sem dado que mostre isso; prefira promoção com data para acabar (skill `promocoes-e-cupons`);
- mexer de novo num preço que mudou há menos de 14 dias;
- mudar vários preços do mesmo item de uma vez.

## Depois da mudança

Com 14 dias, `historico_gerente` mostra o impacto: unidades do item antes e depois e o faturamento da loja. Conte ao dono se valeu: "Depois do aumento, o X-Burger vendeu 4% menos, mas deu R$ 380 a mais de lucro no período."

## Como falar com o dono

- "O X-Burger custa R$ 14,20 para fazer e sai por R$ 28,90: sobram R$ 14,70 (51%)."
- Diga a margem em reais e em %, e quanto o item vende por mês.
- Uma proposta por item, com o motivo e o efeito esperado em uma frase.
