import importlib.util
import pathlib
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def load_check():
    spec = importlib.util.spec_from_file_location("check", HERE / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOOLS = """pub const TOOL_ROLES: &[(&str, &[&str])] = &[
    ("ver_gerente", &["read_manager"]),
    ("propor_preco", &["read_manager"]),
    (
        "update_menu_texts",
        &[
            "update_products",
        ],
    ),
];

pub const TAPI_TOOL_ROLES: &[(&str, &[&str])] = &[
    ("list_payment_methods", &["read_payments"]),
];
"""

RULES = "# Regras\n\nUm pedido direto do dono vai pela ferramenta direta.\nO dono aprova ou recusa as propostas; o gerente não decide a própria proposta.\n"


def skill(name, description, body):
    return f"---\nname: {name}\ndescription: {description}\n---\n\n{body}\n"


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.check = load_check()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        (self.root / "references").mkdir()
        (self.root / "references" / "regras-do-gerente.md").write_text(RULES)
        self.tools = self.root / "mod.rs"
        self.tools.write_text(TOOLS)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, folder, text, rules=True):
        path = self.root / "skills" / folder
        path.mkdir(parents=True)
        (path / "SKILL.md").write_text(text)
        if rules:
            (path / "references").mkdir()
            (path / "references" / "regras-do-gerente.md").write_text(RULES)

    def errors(self):
        return self.check.check(self.root, self.tools)

    def test_rejects_unknown_tool(self):
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `estoque_saldo` e `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("estoque_saldo" in e for e in errors), errors)
        self.assertFalse(any("ver_gerente" in e for e in errors), errors)

    def test_rejects_banned_word_in_description(self):
        self.write("precos", skill("precos", "Sempre que o dono falar de preço.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("sempre" in e for e in errors), errors)

    def test_rejects_name_not_matching_folder(self):
        self.write("precos", skill("precos-e-margem", "Preço e margem da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("precos-e-margem" in e for e in errors), errors)

    def test_accepts_valid_skill(self):
        self.write(
            "precos",
            skill("precos", "Preço e margem da loja.", "Leia `ver_gerente`, depois `propor_preco` e `update_menu_texts`."),
        )
        self.assertEqual(self.errors(), [])

    def test_rejects_tapi_only_tool(self):
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `list_payment_methods`."))
        errors = self.errors()
        self.assertTrue(any("list_payment_methods" in e for e in errors), errors)

    def test_rejects_long_body(self):
        self.write("precos", skill("precos", "Preço e margem da loja.", "linha\n" * 500))
        errors = self.errors()
        self.assertTrue(any("500" in e for e in errors), errors)

    def test_rejects_rules_without_direct_request(self):
        (self.root / "references" / "regras-do-gerente.md").write_text("# Regras\n")
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("pedido direto do dono" in e for e in errors), errors)

    def test_rejects_price_skill_without_unknown_margin(self):
        self.write("precos-e-margem", skill("precos-e-margem", "Preço e margem da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("Sem custo definido a margem desse item é desconhecida" in e for e in errors), errors)

    def test_rejects_cashier_skill_without_no_blame_rule(self):
        self.write("conferencia-de-caixa", skill("conferencia-de-caixa", "Conferência do caixa da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("Nunca aponte uma pessoa" in e for e in errors), errors)

    def test_rejects_manager_skill_without_routine(self):
        self.write("gerente-da-loja", skill("gerente-da-loja", "Revisão da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("## Rotina" in e for e in errors), errors)

    def test_rejects_promotion_skill_without_combo_rules(self):
        self.write("promocoes-e-cupons", skill("promocoes-e-cupons", "Promoções da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("Combo bom dá mais lucro por pedido" in e for e in errors), errors)
        self.assertTrue(any("Nunca suba o preço da bebida" in e for e in errors), errors)

    def test_rejects_finance_skill_without_tax_fix_rules(self):
        self.write("saude-financeira", skill("saude-financeira", "Finanças da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("O ajuste fiscal sempre espera a aprovação do dono" in e for e in errors), errors)
        self.assertTrue(any("senha do certificado e CSC" in e for e in errors), errors)

    def test_rejects_block_scalar_description(self):
        text = "---\nname: precos\ndescription: >\n  Sempre que o dono pedir, você deve usar.\n---\n\nLeia `ver_gerente`.\n"
        self.write("precos", text)
        errors = self.errors()
        self.assertTrue(any("single line" in e for e in errors), errors)

    def test_rejects_description_with_colon_space(self):
        self.write("precos", skill("precos", "Preço: margem da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("': '" in e for e in errors), errors)

    def test_rejects_rules_without_owner_decides(self):
        (self.root / "references" / "regras-do-gerente.md").write_text("Um pedido direto do dono.\n")
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `ver_gerente`."))
        errors = self.errors()
        self.assertTrue(any("o gerente não decide a própria proposta" in e for e in errors), errors)

    def test_rejects_skill_without_rules_copy(self):
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `ver_gerente`."), rules=False)
        errors = self.errors()
        self.assertTrue(any("references/regras-do-gerente.md" in e and "skills/precos" in e for e in errors), errors)

    def test_rejects_stale_rules_copy(self):
        self.write("precos", skill("precos", "Preço e margem da loja.", "Leia `ver_gerente`."))
        (self.root / "skills" / "precos" / "references" / "regras-do-gerente.md").write_text("velho\n")
        errors = self.errors()
        self.assertTrue(any("differs" in e and "skills/precos" in e for e in errors), errors)

    def test_rejects_empty_skills(self):
        errors = self.errors()
        self.assertTrue(any("no skills found" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
