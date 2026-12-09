# Uncensored X

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

[![Uncensored X](guia/assets/hero.jpg)](https://inematds.github.io/uncensored-x/guia/)

[Abrir o guia e o laboratório](https://inematds.github.io/uncensored-x/guia/)

## O que é

Uncensored X reúne os 14 modelos apresentados no comparativo em um catálogo com links e um laboratório para avaliar duas respostas à mesma tarefa. Quatro exercícios de texto conferem uma saída JSON contra um resultado esperado. O laboratório roda no navegador e você cola as respostas dos modelos que quiser comparar.

O comparativo apresentou 51/53 aprovações para a variante hospedada do DeepSeek V4.1 Flash e 47/53 para Gemma 4 12B e Qwen 3.8 27B. Esses números descrevem as condições e a rubrica do teste apresentado. Os links para versões base e famílias são identificados no guia.

## O processo, do início ao fim

1. Abra a seção **Links dos 14 modelos** e escolha dois candidatos.
2. Copie o mesmo enunciado para os dois chats. Use uma conversa nova em cada um.
3. Cole as duas respostas no laboratório e pressione **Conferir respostas**.
4. Compare a correção e anote separadamente o tempo, o custo e a versão do modelo.

## Instalação técnica

O kit usa Python 3.9 ou posterior para preparar páginas estáticas. É possível abrir as páginas existentes diretamente no navegador.

```sh
git clone https://github.com/inematds/uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Abra `http://localhost:8000/guia/`. Os destinos ficam em `dados/modelos.json`, os textos em `dados/pt.json`, `dados/en.json` e `dados/es.json` e o gabarito em `dados/casos.json`. Ao mudar um caso, atualize o enunciado nos três idiomas e regenere as páginas.

## Roadmap de aprendizagem

1. Distinguir local, privado, pesos abertos e comportamento de recusa.
2. Escolher um modelo local e um serviço para uma tarefa com resposta conhecida.
3. Repetir com uma tarefa do seu trabalho e decidir com base em qualidade, tempo, custo e destino dos dados.
