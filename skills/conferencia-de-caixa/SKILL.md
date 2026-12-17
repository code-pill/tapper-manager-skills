---
name: conferencia-de-caixa
description: Conferência do caixa da loja na Tapper. Fechamento de caixa, caixa deu negativo, falta ou sobra no caixa, conferir maquininha, relatório da maquininha não bate, conferir motoboy, Pix não bate, sangria, dinheiro da gaveta, planilha de fechamento. Compara o relatório das maquininhas com o sistema, grupo por grupo, e mostra quais pedidos conferir.
---

# Conferência de caixa

Compara o que as maquininhas cobraram com o que o sistema registrou, grupo por grupo (cada motoboy, balcão, Pix na conta, pago online), e mostra quais pedidos olhar quando algo não bate. Só lê: não muda nada na loja.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "O caixa deu negativo", "faltou dinheiro no caixa", "sobrou no caixa".
- O dono manda a foto do relatório da maquininha, ou a planilha de fechamento, e quer saber se bate.
- "Confere o motoboy", "o Pix não bateu", "como foi o caixa de ontem?".
- A revisão da semana (skill `gerente-da-loja`) achou caixa fechado com diferença.

## Ferramentas

- `reconcile_cashier`: a conferência. Argumentos:
  - `dia` (AAAA-MM-DD). Sem ele, olha ontem antes do meio-dia e hoje depois;
  - loja_id, obrigatório quando o dono tem mais de uma loja;
  - caixa_id, para olhar um caixa só;
  - valores_informados: lista de `{caixa_id, grupo, forma_id, valor}`. O `valor` vai em reais ("36,90", "R$ 36,90" ou 36.9).
- `list_cashiers`: caixas abertos e fechados do período, com a diferença de cada fechamento.
- `get_cashier`: detalhe de um caixa.

## Passo a passo

1. **Dia e loja.** Se o dono não disse o dia, deixe o padrão da ferramenta e diga qual dia está olhando. Com mais de uma loja, pergunte qual.
2. **O que falta.** Peça a foto do relatório de cada maquininha, ou a planilha, ou os valores digitados. Se o dono só quer saber como foi o caixa, siga sem valores.
3. **Primeira chamada, sem valores.** Chame `reconcile_cashier` só com o dia e a loja. Ela devolve a chave de cada `grupo` (por exemplo `balcao`, `motoboy:<id>`, pix_chave, `online`, entrega_sem_motoboy) e o forma_id de cada forma de pagamento.
4. **Ler a foto e mostrar.** Antes de comparar, mostre ao dono os números que leu, com o grupo de cada um: "Maquininha do motoboy A: débito 100,00, crédito 50,00". Se um nome da foto não casar com clareza com um grupo, pergunte.
5. **Segunda chamada, com os valores.** Passe tudo em valores_informados, cada valor com o `grupo` e o forma_id da primeira chamada. Com mais de um caixa, informe também o caixa_id. Sem caixa_id e sem `grupo`, o valor é comparado com o total do dia. Um `grupo` que o caixa não tem é recusado, com a lista dos válidos: use a lista e tente de novo.
6. **Responder** no formato abaixo.

## Como responder

- Uma tabela por caixa: grupo, forma, sistema, maquininha, diferença e situação (bateu, arredondamento, faltou, sobrou).
- A gaveta: esperado, contado e diferença.
- Os pedidos dos grupos com diferença: hora, valor e número. A ferramenta só traz pedidos dos grupos que não bateram.
- A causa mais provável.
- O próximo passo, uma coisa só.

## Regras

- Nunca aponte uma pessoa. Fale de pedido e de maquininha, não de funcionário, motoboy ou atendente.
- Diferença de até R$ 0,05 é arredondamento. Diga isso e siga.
- Causas comuns, nesta ordem:
  1. a cobrança passou em outra maquininha, outro caixa ou outro motoboy;
  2. a forma lançada no sistema é diferente da cobrada (débito, crédito ou Pix);
  3. a cobrança saiu com valor diferente do pedido;
  4. a cobrança não foi feita.
- Se vier o aviso de que a diferença se compensa entre caixas ou grupos, dê essa causa primeiro: provável cobrança em outra maquininha.
- Pago online e Pix na conta não passam pela maquininha. Se o dono somou esses valores no relatório da maquininha, explique e refaça sem eles.
- Não proponha mudança no sistema. A conferência só lê; corrigir lançamento é com o dono.
- Na dúvida, peça o extrato da maquininha com horário e diga os valores exatos a procurar.
- Se a ferramenta avisar que não há caixa aberto naquele dia nessa loja, diga isso e pergunte se o dono quer outro dia.
- Mostre ao dono os números que leu da foto antes de concluir qualquer coisa. Foto borrada ou número duvidoso: peça de novo.

## Exemplo

Dono: "O caixa do dia 10 deu negativo. Mando as fotos das maquininhas."

1. Primeira chamada de `reconcile_cashier` com `dia: 2026-01-10`. Voltam os grupos do caixa do balcão e o forma_id de débito e de crédito.
2. Números lidos da foto, mostrados ao dono: "Maquininha do balcão: débito 40,00, crédito 70,00. Confere?". Ele confirma.
3. Segunda chamada com `valores_informados: [{caixa_id, grupo: "balcao", forma_id: <débito>, valor: "40,00"}, {caixa_id, grupo: "balcao", forma_id: <crédito>, valor: "70,00"}]`.
4. Resposta:

| Balcão | Sistema | Maquininha | Diferença | Situação |
|---|---|---|---|---|
| Débito | R$ 130,00 | R$ 40,00 | -R$ 90,00 | faltou |
| Crédito | R$ 90,00 | R$ 70,00 | -R$ 20,00 | faltou |

Gaveta: esperado R$ 200,00, contado R$ 200,00, sem diferença. Os motoboys e o Pix na conta bateram.

Pedidos do balcão para olhar: #5 às 19h12 (R$ 52,00 no débito), #8 às 20h03 (R$ 78,00 no débito), #11 às 21h30 (R$ 20,00 no crédito).

"A falta está só no balcão, nas duas formas, e a gaveta fechou certa. A causa mais provável é cobrança em outra maquininha: o aviso da ferramenta diz que a diferença se compensa entre grupos. Confira se esses três pedidos foram cobrados na maquininha de algum motoboy. Se puder, mande o extrato dessa maquininha e procure os valores exatos R$ 52,00, R$ 78,00 e R$ 20,00 perto desses horários."
