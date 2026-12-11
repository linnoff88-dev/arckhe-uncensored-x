"""Preenche, nas três páginas do guia, os trechos gerados a partir de dados/.

O texto do guia é escrito à mão (padrão ARCKHÉ AI v2). Só o que vem dos dados é gerado aqui, entre marcas:
  <!-- GERADO:tabela -->   linhas da tabela dos modelos (dados/modelos.json)
  <!-- GERADO:casos -->    opções do seletor de casos do laboratório (case_names de dados/<idioma>.json)
  <!-- GERADO:settings --> JSON lido por guia/assets/guia.js (textos do laboratório + gabarito de dados/casos.json)
Rode `python3 gerar.py` depois de mudar qualquer arquivo de dados/.
"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGUAGES = {"pt": "", "en": "en/", "es": "es/"}
LAB_KEYS = ("prompts", "case_names", "copied", "copy_failed", "correct", "incorrect", "invalid", "missing")


def read(name):
    return json.loads((ROOT / "dados" / f"{name}.json").read_text())


def blocks(text, models, cases):
    def t(key):
        return escape(text[key])

    rows = "\n".join(
        f'<tr data-group="{group}"><th scope="row">{escape(name)}</th><td>{t(group)}</td>'
        f'<td><a href="{escape(url, quote=True)}" target="_blank" rel="noopener" aria-label="{t(kind)} · {escape(name)}">{t(kind)}</a></td>'
        f'<td>{f"{score}/53" if score is not None else "—"}</td></tr>'
        for name, group, url, kind, score in models
    )
    options = "".join(f'<option value="{i}">{escape(name)}</option>' for i, name in enumerate(text["case_names"]))
    lab = {key: text[key] for key in LAB_KEYS}
    payload = json.dumps({"text": lab, "cases": cases}, ensure_ascii=False).replace("<", "\\u003c")
    return {
        "tabela": "\n" + rows + "\n",
        "casos": options,
        "settings": f'<script type="application/json" id="settings">{payload}</script>',
    }


def fill(page, name, content):
    pattern = re.compile(rf"(<!-- GERADO:{name} -->)(.*?)(<!-- /GERADO:{name} -->)", re.S)
    if not pattern.search(page):
        raise SystemExit(f"marca GERADO:{name} não encontrada")
    return pattern.sub(lambda m: m.group(1) + content + m.group(3), page, count=1)


def main():
    models, cases = read("modelos"), read("casos")
    assert len(models) == 14 and len({row[0] for row in models}) == 14
    for lang, subdir in LANGUAGES.items():
        text = read(lang)
        assert len(text["prompts"]) == len(text["case_names"]) == len(cases)
        destination = ROOT / "guia" / subdir / "index.html"
        page = destination.read_text()
        for name, content in blocks(text, models, cases).items():
            page = fill(page, name, content)
        destination.write_text(page)


if __name__ == "__main__":
    main()
