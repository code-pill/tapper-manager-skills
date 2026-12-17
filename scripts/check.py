import argparse
import pathlib
import re
import sys

BANNED = ["confirme", "use antes", "só use", "use para", "você deve", "sempre"]
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CODE = re.compile(r"`([^`\n]+)`")
IDENT = re.compile(r"^[a-z][a-z0-9_]*$")
RULES = "references/regras-do-gerente.md"
RULES_REQUIRED = ["pedido direto do dono", "o gerente não decide a própria proposta"]
MAX_BODY_LINES = 500
REQUIRED = {
    "precos-e-margem": [
        "Sem custo definido a margem desse item é desconhecida",
        "Diga sempre quanto das vendas tem custo conhecido",
    ],
    "gerente-da-loja": [
        "## Rotina",
        "o gerente não decide a própria proposta",
        "medições prontas dos combos do gerente",
        "Uma vez por mês",
    ],
    "promocoes-e-cupons": [
        "A promoção automática não escolhe dia da semana",
        "dias_semana",
        "## Combos que dão lucro",
        "Combo bom dá mais lucro por pedido, mesmo com o ticket igual",
        "Nunca suba o preço da bebida dentro do combo para pagar menos imposto",
        "meta de 33% a 35%",
        "menos de 1 a cada 50 pedidos",
    ],
    "estoque-e-compras": ["Não invente quantidade", "uso_interno"],
    "clientes-e-retorno": [
        "inativo_dias",
        "limite_por_cliente",
        "orcamento_centavos",
        "passe no `propor_cupom` também inativo_dias: 30",
    ],
    "qualidade-da-operacao": ["não mostra o tempo de entrega por hora"],
    "conferencia-de-caixa": ["Nunca aponte uma pessoa", "mostre ao dono os números que leu", "não passam pela maquininha"],
    "saude-financeira": [
        "Grave sempre os dois campos",
        "## Cadastro fiscal e imposto pago a mais",
        "O ajuste fiscal sempre espera a aprovação do dono",
        "O valor pago a mais é uma estimativa para o contador conferir",
        "Certificado, senha do certificado e CSC ficam com o dono no painel",
        "a partir de 01/01/2027 a bebida monofásica perde o desconto de PIS/COFINS e o ICMS-ST continua",
        "Vale para as próximas notas. Notas já emitidas não mudam.",
        "use a mudanca_sugerida que vem no item",
    ],
}


def tool_names(tools_path):
    text = pathlib.Path(tools_path).read_text(encoding="utf-8")
    block = re.search(r"pub const TOOL_ROLES[^=]*=\s*&\[(.*?)\n\];", text, re.S)
    if not block:
        return set()
    return set(re.findall(r'\(\s*"([a-z_]+)",', block.group(1)))


def split(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    meta = {}
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip()
    return meta, text[end + 5:]


def frontmatter_errors(where, meta):
    errors = []
    for key, value in meta.items():
        if value[:1] in (">", "|"):
            errors.append(f"{where}: {key} must be a single line, not a block")
        elif value[:1] not in ("'", '"') and (": " in value or " #" in value):
            errors.append(f"{where}: {key} has ': ' or ' #'; rewrite it")
    return errors


def check_skill(path, tools, rules):
    folder = path.parent.name
    where = f"skills/{folder}/SKILL.md"
    meta, body = split(path.read_text(encoding="utf-8"))
    if meta is None:
        return [f"{where}: missing frontmatter"]
    errors = frontmatter_errors(where, meta)
    copy = path.parent / RULES
    if not copy.exists():
        errors.append(f"skills/{folder}/{RULES}: missing copy of {RULES}")
    elif copy.read_text(encoding="utf-8") != rules:
        errors.append(f"skills/{folder}/{RULES}: differs from {RULES}")
    name = meta.get("name", "")
    if not (1 <= len(name) <= 64) or not NAME.match(name):
        errors.append(f"{where}: invalid name '{name}'")
    if name != folder:
        errors.append(f"{where}: name '{name}' differs from folder '{folder}'")
    description = meta.get("description", "")
    if not (1 <= len(description) <= 1024):
        errors.append(f"{where}: description has {len(description)} chars (1-1024)")
    lowered = description.lower()
    for word in BANNED:
        if word in lowered:
            errors.append(f"{where}: description uses banned word '{word}'")
    for text in REQUIRED.get(folder, []):
        if text not in body:
            errors.append(f"{where}: missing required text '{text}'")
    lines = body.count("\n")
    if lines >= MAX_BODY_LINES:
        errors.append(f"{where}: body has {lines} lines (under {MAX_BODY_LINES})")
    for token in sorted(set(CODE.findall(body))):
        if not IDENT.match(token):
            continue
        if "_" in token and token not in tools:
            errors.append(f"{where}: unknown tool `{token}`")
    return errors


def check(root, tools_path):
    root = pathlib.Path(root)
    tools = tool_names(tools_path)
    errors = []
    if not tools:
        errors.append(f"{tools_path}: no TOOL_ROLES found")
    rules_path = root / RULES
    rules = rules_path.read_text(encoding="utf-8") if rules_path.exists() else ""
    for text in RULES_REQUIRED:
        if text not in rules:
            errors.append(f"{RULES}: missing '{text}'")
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("no skills found")
    for path in skills:
        errors.extend(check_skill(path, tools, rules))
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", required=True)
    parser.add_argument("--root", default=pathlib.Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    errors = check(args.root, args.tools)
    for error in errors:
        print(error)
    if errors:
        sys.exit(1)
    count = len(list(pathlib.Path(args.root).glob("skills/*/SKILL.md")))
    print(f"{count} skills ok")


if __name__ == "__main__":
    main()
