# Uncensored X

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

[![Uncensored X](guia/assets/hero.jpg)](https://inematds.github.io/uncensored-x/guia/en/)

[Open the guide and lab](https://inematds.github.io/uncensored-x/guia/en/)

## What it is

Uncensored X brings together the 14 models featured in the comparison in a catalog with links and a lab for evaluating two responses to the same task. Four text exercises check JSON output against an expected result. The lab runs in your browser, where you can paste responses from any models you want to compare.

In the comparison, the hosted variant of DeepSeek V4.1 Flash passed 51 of 53 tests, while Gemma 4 12B and Qwen 3.8 27B each passed 47 of 53. These results reflect the conditions and scoring rubric of that test. The guide identifies which links point to base versions and which point to model families.

## The process from start to finish

1. Open the **Links to all 14 models** section and choose two candidates.
2. Copy the same prompt into both chats. Start a new conversation in each.
3. Paste both responses into the lab and click **Check responses**.
4. Compare the results and record the time, cost, and model version separately.

## Technical setup

The kit uses Python 3.9 or later to generate static pages. You can open the existing pages directly in your browser.

```sh
git clone https://github.com/inematds/uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Open `http://localhost:8000/guia/`. The link destinations are in `dados/modelos.json`, the text is in `dados/pt.json`, `dados/en.json`, and `dados/es.json`, and the answer key is in `dados/casos.json`. When you change a test case, update its prompt in all three languages and regenerate the pages.

## Learning roadmap

1. Distinguish between running a model locally, keeping data private, having access to open weights, and how a model handles refusals.
2. Choose a local model and a hosted service for a task with a known answer.
3. Repeat with a task from your own work and decide based on quality, time, cost, and where your data goes.