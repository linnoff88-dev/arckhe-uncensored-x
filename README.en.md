# Uncensored X

[![Uncensored X: the right AI for your task](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

> A new AI every week. Which should you use? **Test two on your task.**

[Full video](https://www.youtube.com/watch?v=va2G713L_gw)

## What it is

You want to know which AI gets your task right before you pay for it or send your data outside. This free kit brings three things: **the model links** (the 14 from the comparison, each with its link and where it runs: frontier cloud, other cloud models or on a computer); **the lab** (four questions with an answer key: you paste the answers from two AIs and the page checks them); and **the right questions** (where your text goes, what the scoreboard measures and what it doesn't). Everything runs in the browser. You only need access to two AIs to compare.

## 📖 Guide

Full guide (what it is, who it's for, model links, lab and questions): **https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/en/**

## Start with your AI

Open Claude Code or Codex in a folder of yours and paste:

```text
Read the repository https://github.com/linnoff88-dev/arckhe-uncensored-x (the README, the model list and the lab cases). Explain in plain language what the catalog and the lab do. Then ask me which task from my work I want to test and whether the text of that task can leave my computer. Based on my answers, suggest two models from the catalog to compare and tell me why. Don't install or change anything before I say yes. Once I say yes: help me write a question from my task with the expected answer in JSON, in the same format as the kit's cases, so I can run the same test on both models. If I want to run a model on my computer, first check how much memory I have and which version fits.
```

In the comparison, the hosted DeepSeek V4.1 Flash variant passed 51/53 (US$0.08 for the batch), and Gemma 4 12B and Qwen 3.8 27B, which run on a computer, passed 47/53 each. The 742 responses were judged with criteria that varied by task; the numbers describe the conditions of that test. The guide shows which links lead to the base version and which to the family documentation.

## The process, from start to finish

Who does it: 🧠 you · ⚙️ script · 🤖 Claude Code/Codex.

1. 🧠 Open the guide's **Model links** section and pick two candidates (filter: frontier cloud, other cloud models, runs on a computer).
2. 🧠 In the **lab**, pick a case, copy the question and paste it into both chats, each in a new conversation.
3. ⚙️ Paste both answers and click **Check answers**: `guia/assets/guia.js` compares the JSON with the answer key, in the browser.
4. 🧠 Write down each model's time, cost and version, and repeat with a task from your work.
5. 🤖 (optional) With the request above, the AI writes a case of yours in the same format; ⚙️ `python3 gerar.py` adds it to the lab.
6. 🧠 To publish changes: commit + push (GitHub Pages serves the root; the guide lives at `/guia/`).

---

## Technical installation

The kit uses Python 3.9 or later only to update the pages from `dados/`. The pages open directly in the browser.

```sh
git clone https://github.com/linnoff88-dev/arckhe-uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Open `http://localhost:8000/guia/en/`.

- **Files:** link targets live in `dados/modelos.json`, lab and label texts in `dados/pt.json`, `dados/en.json` and `dados/es.json`, and the answer key in `dados/casos.json`.
- **What `gerar.py` does:** the guide text (`guia/index.html`, `guia/en/`, `guia/es/`) is hand-written in the ARCKHÉ AI v2 standard. The script only replaces what sits between the markers `<!-- GERADO:tabela -->`, `<!-- GERADO:casos -->` and `<!-- GERADO:settings -->` (table rows, lab options and the JSON read by `guia.js`).
- **New case:** answer key in `dados/casos.json` + question and name in the three `dados/*.json`, in the same position; run `python3 gerar.py`. If the number of cases changes, update the "What the question asks" table in the three guides.
- **Quick test:** in the first case, paste `{"total_centavos": 1250}` as answer 1 and `{"total_centavos": 1000}` as answer 2 → 1 matches, 2 differs.
- **Build from scratch:** [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Learning roadmap

1. Tell apart local, private, open weights and refusal behavior.
2. Pick one local model and one service for a task with a known answer.
3. Repeat with a task from your work and decide based on quality, time, cost and where the data goes.
