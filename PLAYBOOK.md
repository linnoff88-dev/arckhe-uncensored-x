# PLAYBOOK — Uncensored X, da pasta vazia ao catálogo com laboratório

Guia (o que é e por que importa): https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/ · Kit pronto: https://github.com/linnoff88-dev/arckhe-uncensored-x

## 1. O que você vai construir

Uma página estática em três idiomas com duas partes:

- **o catálogo**: a lista de modelos de IA com o link de cada um, separada em "nuvem de ponta", "outros na nuvem" e "roda no computador", com filtro;
- **o laboratório**: quatro casos com pergunta e gabarito em JSON; a pessoa cola a resposta de dois modelos e a página confere cada uma no próprio navegador.

```text
dados/modelos.json ─┐
dados/casos.json  ──┼──> gerar.py ──> guia/index.html, guia/en/, guia/es/  (só os trechos marcados GERADO)
dados/pt|en|es.json ┘                         │
                                              └──> guia/assets/guia.js (filtro + conferência do JSON)
```

## 2. Antes de começar

- Python 3.9 ou mais novo, só a biblioteca padrão. Um navegador.
- Custo: zero. Sem API: a conferência roda no navegador de quem abre a página.
- Testado em Linux, Python 3.12, em 09/12/2026.

## 3. A árvore final

```text
uncensored-x/
├── dados/
│   ├── modelos.json   # [nome, grupo (frontier|hosted|local), link, tipo do link (base|family|product), aprovações ou null]
│   ├── casos.json     # gabarito de cada caso (um objeto JSON por caso)
│   └── pt.json, en.json, es.json   # textos do laboratório e dos rótulos da tabela
├── gerar.py           # preenche os trechos GERADO das 3 páginas a partir de dados/
├── guia/
│   ├── index.html, en/index.html, es/index.html   # páginas (texto escrito à mão + trechos gerados)
│   └── assets/        # guia.js, banners, fotos
└── README.md, README.en.md, README.es.md, PLAYBOOK.md
```

## 4. Passos

Quem faz: 🧠 você · ⚙️ script · 🤖 Claude Code/Codex.

### Passo 1 — Criar a pasta e os dados (🧠)

```bash
mkdir -p ~/projetos/arckhe-uncensored-x/dados ~/projetos/arckhe-uncensored-x/guia/assets && cd ~/projetos/uncensored-x
```

Escreva `dados/modelos.json` com uma linha por modelo, por exemplo:

```json
[["Gemma 4 12B", "local", "https://ollama.com/library/gemma4:12b", "product", 47]]
```

Escreva `dados/casos.json` com o gabarito de cada caso (ex.: `[{"total_centavos": 1250}]`) e, em
`dados/pt.json`, a lista `prompts` com as perguntas na mesma ordem, `case_names` com os nomes curtos e os rótulos.

Conferência: `python3 -c "import json;print(len(json.load(open('dados/modelos.json'))))"` → o número de modelos.

### Passo 2 — A página com os trechos marcados (🤖)

Pedido para o Claude Code ou o Codex, aberto na pasta:

```text
Crie guia/index.html no padrão de guia ARCKHÉ AI (copie o CSS e o esqueleto de https://github.com/linnoff88-dev/confere-link/tree/main/guia).
Na seção #modelos, deixe uma tabela com <tbody> vazio entre <!-- GERADO:tabela --> e <!-- /GERADO:tabela -->, e os botões de filtro com data-filter="all|frontier|hosted|local".
Na seção #laboratorio, um <select id="case"> entre <!-- GERADO:casos --> e <!-- /GERADO:casos -->, um bloco #prompt, um botão #copy, duas <textarea> com um <p class="status"> cada, o botão #check e um bloco #expected.
No fim, <script type="application/json" id="settings"> entre <!-- GERADO:settings --> e <!-- /GERADO:settings -->. Não ponha comando de terminal na página.
```

### Passo 3 — O gerador (🤖 ou cópia)

`gerar.py` lê `dados/` e troca só o que está entre cada par de marcas `GERADO`, nas três páginas.
Assim o texto do guia (escrito à mão) e os dados (gerados) não se atropelam.

```bash
curl -fsSLO https://raw.githubusercontent.com/linnoff88-dev/arckhe-uncensored-x/main/gerar.py
python3 gerar.py
```

Conferência: `git diff --stat` mostra só as linhas da tabela, dos casos e do JSON de configuração.

### Passo 4 — A conferência no navegador (🤖 ou cópia)

`guia/assets/guia.js` lê o JSON `#settings`, liga o filtro da tabela e, ao clicar em "Conferir respostas",
aceita a resposta pura ou dentro de um bloco de código, faz `JSON.parse` e compara chave a chave com o gabarito
(mesmo número de chaves, mesmos valores). Resultado: confere, difere, JSON inválido ou resposta vazia.

```bash
curl -fsSL -o guia/assets/guia.js https://raw.githubusercontent.com/linnoff88-dev/arckhe-uncensored-x/guia/assets/guia.js
```

### Passo 5 — Testar (⚙️)

```bash
python3 gerar.py && python3 -m http.server 8000
```

Abra `http://localhost:8000/guia/`, escolha o caso "Cálculo", cole `{"total_centavos": 1250}` na resposta 1 e
`{"total_centavos": 1000}` na resposta 2 e clique em "Conferir respostas". Esperado: a 1 confere, a 2 difere.
Repita em `/guia/en/` e `/guia/es/`.

### Passo 6 — Publicar (🧠)

Commit e push; o GitHub Pages serve a raiz do repo e o guia fica em `https://<conta>.github.io/arckhe-uncensored-x/guia/`.

## 5. Mudar um caso ou um modelo

- Modelo novo: uma linha em `dados/modelos.json` (o `gerar.py` confere que são 14 nomes distintos; ajuste a trava se mudar a lista).
- Caso novo: gabarito em `dados/casos.json` + pergunta e nome nos três `dados/*.json`, na mesma posição. Rode `python3 gerar.py`.
