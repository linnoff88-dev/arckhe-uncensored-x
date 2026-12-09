"""Gera as três páginas estáticas a partir dos modelos e textos do kit."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GUIDE = "https://inematds.github.io/uncensored-x/guia/"
REPO = "https://github.com/inematds/uncensored-x/"
LANGUAGES = {"pt": "", "en": "en/", "es": "es/"}


def read(name):
    return json.loads((ROOT / "dados" / f"{name}.json").read_text())


def render(lang, text, models, cases, video):
    subdir = LANGUAGES[lang]
    prefix = "../" if subdir else ""
    html_lang = "pt-BR" if lang == "pt" else lang

    def t(key):
        return escape(text[key])

    def asset(name):
        return f"{prefix}assets/{name}"

    langs = "".join(
        f'<a href="{prefix}{path}index.html" lang="{code}"'
        + (' aria-current="page"' if code == lang else "")
        + f'>{code.upper()}</a>'
        for code, path in LANGUAGES.items()
    )
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{GUIDE}{path}">'
        for code, path in LANGUAGES.items()
    )
    buttons = "".join(
        f'<button type="button" data-filter="{group}" aria-pressed="{str(group == "all").lower()}">{t(group)}</button>'
        for group in ("all", "frontier", "hosted", "local")
    )
    rows = "".join(
        f'<tr data-group="{group}"><td>{escape(name)}</td><td>{t(group)}</td>'
        f'<td><a href="{escape(url, quote=True)}" aria-label="{t(kind)} · {escape(name)}">{t(kind)}</a></td>'
        f'<td>{f"{score}/53" if score is not None else "—"}</td></tr>'
        for name, group, url, kind, score in models
    )
    steps = "".join(
        f"<li><div><h3>{escape(title)}</h3><p>{escape(body)}</p></div></li>"
        for title, body in text["steps"]
    )
    options = "".join(f'<option value="{i}">{escape(name)}</option>' for i, name in enumerate(text["case_names"]))
    answers = "".join(
        f'<div><label for="answer-{i}">{t("answer")} {i}</label><textarea id="answer-{i}" spellcheck="false"></textarea>'
        f'<p class="status" role="status"></p></div>' for i in (1, 2)
    )
    payload = json.dumps({"text": text, "cases": cases}, ensure_ascii=False).replace("<", "\\u003c")
    video_html = f"<p>{t('video_pending')}</p>"
    if video:
        video_id = video["youtube_id"]
        video_html = (
            f'<iframe class="video-frame" loading="lazy" src="https://www.youtube-nocookie.com/embed/{escape(video_id)}"'
            f' title="{t("video")}" allowfullscreen></iframe>'
            f'<p><a href="https://www.youtube.com/watch?v={escape(video_id)}">{t("video_open")}</a></p>'
        )
    video_nav = f'<a href="#video">{t("video")}</a>' if video else ""
    return f"""<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Uncensored X · {t('title')}</title>
<meta name="description" content="{t('summary')}">
<link rel="canonical" href="{GUIDE}{subdir}">
{alternates}
<link rel="stylesheet" href="{asset('guia.css')}">
</head>
<body>
<a class="skip" href="#conteudo">{t('skip')}</a>
<header><nav class="wrap">
<div class="nav-links"><a class="brand" href="https://inema.club/">INEMA.CLUB</a><a class="pro" href="https://inema.pro/">PRO</a></div>
<div class="nav-links"><a href="#modelos">{t('catalog')}</a><a href="#comecar">{t('test')}</a>{video_nav}</div>
<div class="langs">{langs}<button class="icon" id="theme" aria-label="{t('toggle')}" title="{t('toggle')}" type="button">◐</button></div>
</nav></header>
<main class="wrap" id="conteudo">
<div class="hero">
<div><strong>UNCENSORED X</strong><h1>{t('title')}</h1><p id="resumo">{t('summary')}</p>
<div class="actions"><a class="button primary" href="#modelos">{t('catalog')}</a><a class="button" href="#comecar">{t('test')}</a></div></div>
<img src="{asset('hero.jpg')}" alt="" width="1400" height="788" fetchpriority="high">
</div>
<section id="modelos"><h2>{t('catalog')}</h2><p>{t('catalog_intro')}</p><div class="filters">{buttons}</div>
<div class="table-wrap"><table><thead><tr><th scope="col">{t('model')}</th><th scope="col">{t('group')}</th>
<th scope="col">{t('link')}</th><th scope="col">{t('score')}</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="extras"><h3>{t('extra_heading')}</h3><p>{t('extra')}</p>
<a href="https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2">Claude Fable 5.2</a>
<a href="https://platform.claude.com/docs/en/models/overview">Claude Opus 4.8</a>
<a href="https://www.kimi.com/">Kimi K3</a></div></section>
<section id="passos"><h2>{t('roadmap')}</h2><img class="grade" src="{asset('grade.jpg')}" alt="" width="1400" height="788" loading="lazy"><ol class="steps">{steps}</ol><p>{t('local_start')} <a href="https://ollama.com/download">Ollama</a></p></section>
<section id="comecar"><h2>{t('test')}</h2><p>{t('test_intro')}</p>
<div class="test-box"><label for="case">{t('case')}</label> <select id="case">{options}</select>
<blockquote id="prompt">{escape(text['prompts'][0])}</blockquote>
<button type="button" id="copy">{t('copy')}</button> <span id="copy-status" role="status"></span>
<div class="fields">{answers}</div><button class="primary" id="check" type="button">{t('evaluate')}</button>
<details><summary>{t('expected')}</summary><pre id="expected"></pre></details></div></section>
<section id="prova"><h2>{t('reading')}</h2><p>{t('figures')}</p></section>
<section id="video"><h2>{t('video')}</h2>{video_html}</section>
<section><h2>{t('end')}</h2><div class="actions"><a class="button primary" href="#comecar">{t('test')}</a><a href="{REPO}">{t('technical')}</a></div></section>
</main>
<footer><div class="wrap"><a class="brand" href="https://inema.club/">INEMA.CLUB</a> · <a href="{REPO}">{t('repo')}</a></div></footer>
<script type="application/json" id="settings">{payload}</script>
<script src="{asset('guia.js')}" defer></script>
</body>
</html>
"""


def main():
    models, cases = read("modelos"), read("casos")
    assert len(models) == 14 and len({row[0] for row in models}) == 14
    video_file = ROOT / "dados/video.json"
    video = read("video") if video_file.exists() else None
    for lang, subdir in LANGUAGES.items():
        text = read(lang)
        assert len(text["prompts"]) == len(text["case_names"]) == len(cases)
        destination = ROOT / "guia" / subdir / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(render(lang, text, models, cases, video))


if __name__ == "__main__":
    main()
