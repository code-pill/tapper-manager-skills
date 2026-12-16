---
name: promocoes-e-cupons
description: Promoções e cupons da loja na Tapper. Criar promoção, desconto, cupom, dia fraco, item parado, promoção de terça, cupom para quem sumiu, a promoção valeu a pena, quantas vezes o cupom foi usado, pausar ou reativar promoção ou cupom, montar combo que dá lucro, pausar combo. Propõe promoções dentro do desconto e da duração que o dono permite e mede o resultado depois.
---

# Promoções e cupons

Decide quando uma promoção ou um cupom ajudam o lucro, propõe dentro do limite do dono e conta depois se valeu.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Vale fazer promoção?", "terça está fraca, o que eu faço?".
- "Cria um cupom", "a promoção da semana passada valeu?".
- "Pausa a promoção", "reativa o cupom BEMVINDO".
- "Monta um combo", "esse combo está valendo?".

## Ferramentas

- `list_campaigns`: promoções automáticas (sem código), com período e desconto.
- `list_coupons`: cupons (o código que o cliente digita) e quantas vezes foram usados.
- `coupon_report`: uso, desconto dado, faturamento e clientes novos por cupom.
- `sales_summary`: faturamento e pedidos do período, com a comparação.
- `menu_performance`: itens parados.
- `operations_report`: pedidos por dia da semana e por hora, e o tempo de entrega.
- `cancellations_report`: a operação aguenta mais pedidos?
- `historico_gerente`: promoções e combos anteriores e o impacto.
- `items_bought_together`: os itens que saem juntos no mesmo pedido.
- `ver_margem`: o lucro de cada prato por canal e o prato isca.
- `simular_combo`: a conta de um combo antes de propor, sem gravar.
- `ver_gerente`: autonomia e limites de desconto e de duração.
- `propor_promocao`, `propor_promocao_ativa`, `propor_cupom`, `propor_cupom_editar`, `propor_cupom_ativo`, `propor_combo` e `propor_combo_ativo`: promoções, cupons e combos, quando a ideia é sua.

## Passo a passo

1. **Regras.** `ver_gerente`: o nível da área e os limites (padrão sugerido: até 15% de desconto e até 7 dias).
2. **Trava de reputação.** `operations_report` e `cancellations_report`. Se o atraso ou o cancelamento estiverem altos, não proponha promoção: mais pedidos pioram a experiência. Proponha resolver a operação (skill `qualidade-da-operacao`).
3. **Onde ajuda:**
   - **dia fraco:** `operations_report` traz os pedidos por dia da semana; o dia com menos pedidos;
   - **item parado:** `menu_performance`; item com bom lucro e pouca saída;
   - **cliente que sumiu:** skill `clientes-e-retorno`.
4. **O que já existe.** `list_campaigns` e `list_coupons`: não crie uma promoção igual a uma ativa.
5. **O que já foi feito.** `historico_gerente`: veja o impacto de promoções anteriores. Repita o que funcionou; não repita o que não funcionou.
6. **Tamanho.** Fique dentro do desconto e da duração máximos do dono. Promoção sem data para acabar nunca cabe no limite de duração e fica esperando o dono. Cupom de valor fixo é medido em % do ticket médio da loja.
7. **Promoção ou cupom?** A promoção automática não escolhe dia da semana: ela vale todos os dias, do início ao fim. Para um dia fraco, use um cupom com os dias da semana (dias_semana, de 0 = domingo a 6 = sábado), ou uma promoção de um dia só, com início e fim na mesma data.
8. **Proposta:**
   - promoção nova: `propor_promocao` com {nome, inicio, fim, percentual ou itens, canais};
   - cupom novo: `propor_cupom` com {nome, codigo, tipo, fim, percentual ou valor_centavos, dias_semana, limite_usos ou orcamento_centavos}. O cupom exige um limite de usos ou um orçamento;
   - pausar ou reativar: `propor_promocao_ativa` com {id, ativa}, ou `propor_cupom_ativo` com {id, ativo};
   - editar cupom: `propor_cupom_editar` com o id e só os campos que mudam.

   Simule antes. No motivo, o dado (o dia fraco, o item parado); no efeito esperado, pedidos ou lucro a mais.

## Combos que dão lucro

Combo bom dá mais lucro por pedido, mesmo com o ticket igual. Um combo que só aumenta o ticket e derruba o lucro não serve.

1. **Candidatos.** `items_bought_together` mostra o que sai junto. `ver_margem` mostra o lucro de cada prato; o prato com o aviso de pensar em combo (lucro próprio baixo, mas os pedidos com ele lucram acima da média) é o prato isca, bom para puxar o combo.
2. **Conta.** `simular_combo` com os itens e o preço. Ele mostra, no balcão e no site, o desconto sobre os avulsos, o lucro do combo, o lucro dos mesmos itens avulsos e o do item principal sozinho, e o CMV contra a meta de 33% a 35%. Se o combo lucra menos que o item principal sozinho, se o CMV passa da meta ou se falta custo de algum item, ajuste o preço ou troque os itens antes de propor.
3. **Proposta.** `propor_combo` com {nome, descricao, itens: [{produto, quantidade}], preco}, com o mesmo preço simulado. O combo entra sozinho só dentro do limite de desconto do dono; o limite de dias não vale para combo. Fica esperando o dono quando falta custo, quando o CMV passa da meta, quando lucra menos que o item sozinho ou quando a loja já tem 2 combos do gerente no ar.
4. **Imposto.** Nunca suba o preço da bebida dentro do combo para pagar menos imposto. Isso é fraude. Imposto pago a mais se resolve no cadastro fiscal (skill `saude-financeira`).
5. **Teste de 14 dias.** Com 14 dias, `historico_gerente` mostra o lucro por pedido antes e depois, o ticket e quantos combos saíram. Proponha a pausa com `propor_combo_ativo` e {combo_id, ativo: false} quando o lucro por pedido não melhorou ou quando o combo vendeu menos de 1 a cada 50 pedidos.

## O desconto paga a promoção?

Antes de propor, faça a conta simples: o desconto sai da margem. Com 15% de desconto num item de 40% de margem, a margem cai para 25%: a promoção só compensa se trouxer pelo menos 60% mais vendas do item no período, ou clientes novos que voltem. Diga essa conta ao dono.

## O que propor e o que não propor

Propor:

- cupom com os dias da semana do dia mais fraco, ou promoção de um dia só;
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
- "Proponho o cupom TERCA10, 10% na pizza grande, só às terças, nas próximas 2 semanas. Se vender 20% a mais, a loja ganha uns R$ 240 a mais por terça."
- Diga se a proposta foi aplicada ou espera o dono, e por quê.
