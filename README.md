# Gerente de IA da Tapper

Skills que ensinam o seu assistente de IA (ChatGPT, Claude ou Gemini) a agir como **gerente da sua loja na Tapper**: olhar vendas, cardápio, preços, promoções, clientes, estoque e finanças, e sugerir o que fazer para a loja lucrar mais, com bom atendimento e boa reputação.

O assistente usa as ferramentas do servidor MCP da Tapper (`https://mcp.tapper.com.br/mcp`). Você entra com a sua conta da Tapper e escolhe, no painel, o que o gerente pode fazer sozinho e o que espera a sua aprovação.

## As skills

| Skill | Para quê |
|---|---|
| `gerente-da-loja` | Revisão completa da loja e as 3 ações mais importantes da semana. Ensina a montar a rotina semanal. |
| `saude-financeira` | Resultado do mês, despesas fora do padrão, ponto de equilíbrio, perdas de estoque, quanto do faturamento entra no imposto e a revisão do cadastro fiscal com o imposto pago a mais. |
| `precos-e-margem` | Lucro e CMV de cada prato por canal, meta de CMV de 33% a 35%, simulação de preço e ajustes dentro do limite. |
| `performance-do-cardapio` | O que vende e dá lucro, destaques, adicionais, combos, textos e fotos. |
| `promocoes-e-cupons` | Quando fazer promoção, cupom ou combo, e se valeu a pena. |
| `clientes-e-retorno` | Quem parou de pedir e como trazer de volta. |
| `estoque-e-compras` | Estoque de revenda e por ficha técnica, contagem, perdas e compras. |
| `qualidade-da-operacao` | Cancelamentos e atrasos que custam dinheiro e reputação. |

As regras comuns a todas estão em [`references/regras-do-gerente.md`](references/regras-do-gerente.md).

## Como instalar

### ChatGPT

As skills vêm junto com o app da Tapper no diretório de apps do ChatGPT. Conecte o app da Tapper e entre com a sua conta.

### Claude Code

```
/plugin marketplace add code-pill/tapper-manager-skills
/plugin install tapper-manager@tapper-manager-skills
```

O plugin já traz o servidor MCP da Tapper. Na primeira chamada, o Claude abre a tela de login da Tapper.

### Gemini CLI

```
gemini extensions install https://github.com/code-pill/tapper-manager-skills
```

A extensão traz o servidor MCP da Tapper, as skills e o `GEMINI.md` com as regras comuns.

## Para quem mantém

```
python3 -m unittest scripts/test_check.py
python3 scripts/check.py --tools ../mcp-server/src/tools/mod.rs
```

A checagem confere o formato de cada skill e se toda ferramenta citada existe no servidor MCP.

As regras comuns ficam em `references/regras-do-gerente.md` e cada skill leva uma cópia em `skills/<nome>/references/`, para a skill funcionar sozinha em qualquer plataforma. Depois de mudar as regras, rode `scripts/sync_rules.sh`; a checagem falha se alguma cópia ficar diferente.

## Licença

MIT.
