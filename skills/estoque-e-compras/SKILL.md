---
name: estoque-e-compras
description: Estoque da loja na Tapper. Montar o estoque, ficha técnica, revenda, o que está acabando, o que comprar, lançar compra, nota fiscal de compra (XML, foto ou papel), contagem de estoque, perda, vencido, estragado, saldo não bate, custo dos itens. Ajuda a montar o estoque por revenda ou ficha técnica, propõe contagens e perdas e mostra o que comprar.
---

# Estoque e compras

Ajuda a montar o estoque, mostra o que está acabando e o que comprar, lança notas de compra e cuida de contagens e perdas.

Leia antes as regras comuns: [regras do gerente](references/regras-do-gerente.md).

## Quando entra

- "Quero controlar meu estoque", "como monto a ficha técnica?".
- "O que está acabando?", "o que eu compro esta semana?".
- "Chegou a compra do queijo", "joguei fora 2 kg de presunto", "o estoque não bate".
- "Lança essa nota", o dono manda o XML, a foto ou o PDF de uma nota fiscal de compra.

## Ferramentas

- `ver_estoque`: saldo, acabando, custo, lançamentos e histórico de um item.
- `item_estoque`: cria ou edita um item do estoque (o que se compra e se conta).
- `ficha_tecnica`: o que cada venda gasta do estoque; modos ficha, revenda e desligado.
- `lancar_compra`: entrada de compra; atualiza saldo e custo médio.
- `importar_nota_de_compra`: lê a nota (XML, link de envio ou nota lida da foto) e monta um rascunho com a proposta de cada linha.
- `lancar_nota_de_compra`: lança o rascunho no estoque e no financeiro, com uma decisão por linha.
- `listar_notas_de_compra`: rascunhos, notas lançadas e estornadas.
- `estornar_nota_de_compra`: desfaz uma nota lançada errada (estoque, custo e despesas em aberto).
- `lancar_contagem`: o saldo passa a ser o contado.
- `lancar_perda`: tira do saldo o que venceu, estragou ou foi para uso interno.
- `propor_contagem` e `propor_perda`: contagem e perda com as quantidades que o dono informou.
- `ver_margem` com a visão custo_subindo: pratos cujo custo subiu com a compra.

## Revenda ou ficha técnica

- **Revenda:** o que é comprado pronto e vendido como veio (lata de refrigerante, água, cerveja, doce embalado). O próprio produto do cardápio é o item do estoque. Use `ficha_tecnica` no modo revenda; não crie um item separado.
- **Ficha:** o que é montado ou preparado na hora (lanche, pizza, prato, suco natural). Cada linha da ficha gasta um item do estoque (pão, carne, queijo).

Item do estoque é o que se compra e se conta. Ingrediente é o que aparece no cardápio para o cliente tirar ou trocar.

## Passo a passo para montar

1. Comece pelos itens que mais vendem (`menu_performance`): eles fazem a maior parte do custo.
2. Para cada produto, sugira revenda ou ficha e mostre ao dono.
3. Ficha: leia com `ficha_tecnica`, monte a partir dos ingredientes do produto, proponha quantidades típicas se o dono não souber, simule, mostre o custo e grave quando o dono concordar.
4. Itens que ainda não existem: crie com `item_estoque`, simulando antes.

Montar o estoque é trabalho junto com o dono: cada gravação aqui é pedido dele, com a simulação mostrada antes.

## O que comprar

1. `ver_estoque` com a visão acabando: itens esgotados ou abaixo do mínimo e o que faltou.
2. `ver_estoque` com a visão historico de um item mostra o ritmo de consumo; estime para quantos dias o saldo dá.
3. Monte a lista de compras com a quantidade para a próxima semana. Não lance a compra: compra é lançada quando chega, e é pedido do dono.

## Nota de compra

O dono só entrega a nota; o trabalho pesado é seu. Uma nota é uma compra inteira: entra no estoque, atualiza o custo e lança as parcelas no financeiro.

1. **Prefira o arquivo XML** (vem no e-mail do fornecedor). Mande o arquivo em `importar_nota_de_compra`. No celular o arquivo às vezes não chega: a resposta traz um link de envio. Mande o link ao dono, espere ele dizer que enviou e chame de novo com o envio.
2. **Foto, PDF ou papel:** leia a nota inteira e mande em nota_transcrita as linhas (descrição, unidade, quantidade e total da linha), a chave (44 números), o total, o frete e o desconto quando estiverem legíveis. Se a soma não bater, releia a foto antes de perguntar ao dono.
3. **Cada linha:**
   - vínculo conhecido (o mesmo produto do fornecedor já foi lançado antes): segue como está;
   - candidato parecido ou mesmo código de barras: confirme com o dono, todos de uma vez, junto com o resto;
   - na dúvida entre um item que já existe e um item novo, pergunte: um item duplicado é pior que uma pergunta a mais;
   - produto do cardápio comprado pronto e revendido (refrigerante, cerveja, água) entra no item de revenda, não vira item novo;
   - confira a embalagem: uma caixa com 12 latas é fator 12; um fardo de 5 kg é fator 5000.
   - chegou menos do que a nota diz: pergunte quanto chegou e informe em chegou, na unidade da nota. Se uma caixa veio incompleta (12 latas na nota, 10 na caixa), informe em chegou_unidades o total que chegou da linha, em unidades, gramas ou mililitros. Entra só isso no estoque, sem encarecer o que chegou, e a falta fica registrada para cobrar do fornecedor. Falta na entrega não é perda: não use `lancar_perda`.
4. **Linha que não é estoque** (gás, limpeza, serviço, embalagem que ninguém conta) vai para o financeiro como despesa, na categoria certa. Linha que não interessa fica de fora (ignorar).
5. **Pagamento:** se a nota não diz como foi paga, pergunte ao dono se já pagou (quando e como) ou se vai pagar depois (quando). Se a importação mostrar despesas já lançadas que podem ser o boleto desta nota, pergunte antes de vincular.
6. **Sempre simule** `lancar_nota_de_compra`, mostre ao dono o que vai entrar e só lance depois do sim. Se faltou mercadoria, diga o que faltou, o valor e de qual fornecedor cobrar. Depois diga quais itens novos ficaram para revisar no painel e chame `ver_margem` com a visão custo_subindo, como numa compra.
7. **Nota lançada errada:** estorne a nota com `estornar_nota_de_compra`, não o lançamento de estoque. Se o dono só percebeu a falta depois de lançar, é o mesmo caminho: estorne, importe de novo e lance com o que chegou. Nota repetida não se lança duas vezes: mostre a anterior com `listar_notas_de_compra`.

## Compra, contagem e perda

- **Compra** (`lancar_compra`): é pedido do dono, quando a mercadoria chega. Simule e grave depois que ele concordar. Não existe proposta de compra. Se o dono tem a nota fiscal, prefira a nota (seção acima).
- **Depois da compra:** chame `ver_margem` com a visão custo_subindo. Se algum prato passou do topo da meta de CMV de algum canal com o custo novo (35% no balcão; no marketplace e na revenda a meta é outra), avise o dono com o prato, o canal, o custo antes e depois, e ofereça rever o preço (skill `precos-e-margem`).
Não invente quantidade. Contagem e perda gravam o número enviado no saldo da loja, e você não conta nada nem vê validade. Os números vêm do dono.

- **Contagem:**
  - o dono diz o que contou e pede para lançar → pedido direto: `lancar_contagem`, simulando antes;
  - você acha que o saldo não bate (saldo negativo, item esgotado que ainda vende) → peça ao dono para contar esses itens. Não há proposta sem os números dele;
  - o dono passou as quantidades contadas, mas não pediu para lançar (por exemplo, numa conversa sobre compras) → proponha com `propor_contagem` e {itens: [{item, quantidade, unidade}]}.
- **Perda:**
  - o dono conta que algo estragou e pede para lançar → pedido direto: `lancar_perda`, simulando antes;
  - o dono contou a perda, mas não pediu para lançar → `propor_perda` com {motivo_perda, itens: [{item, quantidade, unidade}]}. O motivo_perda é vencido, estragado, uso_interno ou outro; o motivo de fora é o porquê da proposta.
- Se a perda deixar o saldo negativo, sugira ao dono uma contagem.

## O que propor e o que não propor

Propor:

- contagem ou perda com as quantidades que o dono informou.

Recomendar ao dono:

- contar os itens com saldo negativo ou que não batem com a venda.

Não propor:

- contagem ou perda com quantidade que o dono não deu;
- compra (é do dono);
- mudar a ficha técnica sem o dono ver as quantidades.

## Como falar com o dono

- "O queijo muçarela dá para mais 2 dias no ritmo atual. Na semana passada vocês gastaram 18 kg."
- "Lista de compras para a semana: muçarela 20 kg, calabresa 8 kg, lata de Coca 4 fardos."
- Diga o valor do que foi perdido: "As perdas de novembro somaram R$ 420; a maior foi presunto vencido."
