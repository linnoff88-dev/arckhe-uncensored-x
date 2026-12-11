# Uncensored X

[![Uncensored X: a IA certa para a sua tarefa](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

> Toda semana sai IA nova. Você não sabe qual usar. **Teste duas na sua tarefa.**

[Vídeo completo](https://www.youtube.com/watch?v=va2G713L_gw)

## O que é

Você quer saber qual IA acerta a sua tarefa antes de pagar por ela ou de mandar os seus dados para fora. Este kit gratuito traz três coisas: **os links dos modelos** (os 14 do comparativo, cada um com o link e o lugar onde roda: nuvem de ponta, outros na nuvem ou no computador); **o laboratório** (quatro perguntas com gabarito: você cola a resposta de duas IAs e a página confere); e **as perguntas certas** (onde o seu texto circula, o que o placar mede e o que ele não mede). Tudo roda no navegador. Você só precisa de acesso a duas IAs para comparar.

## 📖 Guia de uso

Guia completo (o que é, para quem, links dos modelos, laboratório e perguntas): **https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/**

## Comece pela sua IA

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/linnoff88-dev/arckhe-uncensored-x (o README, a lista de modelos e os casos do laboratório). Me explique em linguagem simples o que o catálogo e o laboratório fazem. Depois me pergunte qual tarefa do meu trabalho eu quero testar e se o texto dessa tarefa pode sair do meu computador. Com as minhas respostas, sugira dois modelos do catálogo para comparar e diga por quê. Não instale nem mude nada antes do meu sim. Com o meu sim: me ajude a escrever uma pergunta da minha tarefa com a resposta esperada em JSON, no mesmo formato dos casos do kit, para eu fazer o mesmo teste nos dois modelos. Se eu quiser rodar um modelo no meu computador, confira antes quanta memória eu tenho e qual versão cabe.
```

No comparativo, a variante hospedada do DeepSeek V4.1 Flash teve 51/53 aprovações (US$ 0,08 pelo lote) e Gemma 4 12B e Qwen 3.8 27B, que rodam no computador, 47/53 cada. As 742 respostas foram avaliadas com critérios que variavam por tarefa; os números descrevem as condições daquele teste. O guia diz quais links levam à versão-base e quais à documentação da família.

## O processo, do início ao fim

Quem faz: 🧠 você · ⚙️ script · 🤖 Claude Code/Codex.

1. 🧠 Abra a seção **Os links dos modelos** do guia e escolha dois candidatos (filtro: nuvem de ponta, outros na nuvem, roda no computador).
2. 🧠 No **laboratório**, escolha um caso, copie a pergunta e cole nos dois chats, cada um numa conversa nova.
3. ⚙️ Cole as duas respostas e clique em **Conferir respostas**: `guia/assets/guia.js` compara o JSON com o gabarito, no navegador.
4. 🧠 Anote tempo, custo e versão de cada modelo e repita com uma tarefa do seu trabalho.
5. 🤖 (opcional) Com o pedido acima, a IA escreve um caso seu no mesmo formato; ⚙️ `python3 gerar.py` põe o caso no laboratório.
6. 🧠 Para publicar mudanças: commit + push (GitHub Pages serve a raiz; o guia fica em `/guia/`).

---

## Instalação técnica

O kit usa Python 3.9 ou posterior só para atualizar as páginas a partir de `dados/`. As páginas abrem direto no navegador.

```sh
git clone https://github.com/linnoff88-dev/arckhe-uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Abra `http://localhost:8000/guia/`.

- **Arquivos:** os destinos ficam em `dados/modelos.json`, os textos do laboratório e dos rótulos em `dados/pt.json`, `dados/en.json` e `dados/es.json` e o gabarito em `dados/casos.json`.
- **O que o `gerar.py` faz:** o texto do guia (`guia/index.html`, `guia/en/`, `guia/es/`) é escrito à mão no padrão ARCKHÉ AI v2. O script troca só os trechos entre as marcas `<!-- GERADO:tabela -->`, `<!-- GERADO:casos -->` e `<!-- GERADO:settings -->` (linhas da tabela, opções do laboratório e o JSON lido pelo `guia.js`).
- **Caso novo:** gabarito em `dados/casos.json` + pergunta e nome nos três `dados/*.json`, na mesma posição; rode `python3 gerar.py`. Se mudar a quantidade de casos, ajuste a tabela "O que a pergunta pede" nos três guias.
- **Teste rápido:** no caso "Cálculo", cole `{"total_centavos": 1250}` na resposta 1 e `{"total_centavos": 1000}` na 2 → a 1 confere, a 2 difere.
- **Construir do zero:** [PLAYBOOK.md](PLAYBOOK.md).

## Roadmap de aprendizagem

1. Distinguir local, privado, pesos abertos e comportamento de recusa.
2. Escolher um modelo local e um serviço para uma tarefa com resposta conhecida.
3. Repetir com uma tarefa do seu trabalho e decidir com base em qualidade, tempo, custo e destino dos dados.
