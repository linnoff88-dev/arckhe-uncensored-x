# Uncensored X

[![Uncensored X: la IA correcta para tu tarea](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

> Cada semana, IA nueva. No sabes cuál usar. **Prueba dos en tu tarea.**

[Video completo](https://www.youtube.com/watch?v=va2G713L_gw)

## Qué es

Quieres saber qué IA acierta tu tarea antes de pagar por ella o de mandar tus datos afuera. Este kit gratuito trae tres cosas: **los enlaces de los modelos** (los 14 de la comparativa, cada uno con su enlace y dónde funciona: nube de punta, otros modelos en la nube o en la computadora); **el laboratorio** (cuatro preguntas con referencia: pegas la respuesta de dos IA y la página la verifica); y **las preguntas correctas** (por dónde circula tu texto, qué mide el marcador y qué no mide). Todo funciona en el navegador. Solo necesitas acceso a dos IA para comparar.

## 📖 Guía

Guía completa (qué es, para quién, enlaces de los modelos, laboratorio y preguntas): **https://linnoff88-dev.github.io/arckhe-uncensored-x/guia/es/**

## Empieza con tu IA

Abre Claude Code o Codex en una carpeta tuya y pega:

```text
Lee el repositorio https://github.com/linnoff88-dev/arckhe-uncensored-x (el README, la lista de modelos y los casos del laboratorio). Explícame en lenguaje sencillo qué hacen el catálogo y el laboratorio. Después pregúntame qué tarea de mi trabajo quiero probar y si el texto de esa tarea puede salir de mi computadora. Con mis respuestas, sugiere dos modelos del catálogo para comparar y dime por qué. No instales ni cambies nada antes de mi sí. Con mi sí: ayúdame a escribir una pregunta de mi tarea con la respuesta esperada en JSON, en el mismo formato de los casos del kit, para hacer la misma prueba en los dos modelos. Si quiero ejecutar un modelo en mi computadora, revisa antes cuánta memoria tengo y qué versión cabe.
```

En la comparativa, la variante alojada de DeepSeek V4.1 Flash aprobó 51/53 (US$ 0,08 por el lote), y Gemma 4 12B y Qwen 3.8 27B, que funcionan en la computadora, 47/53 cada uno. Las 742 respuestas se evaluaron con criterios que variaban por tarea; las cifras describen las condiciones de esa prueba. La guía indica qué enlaces llevan a la versión base y cuáles a la documentación de la familia.

## El proceso, de principio a fin

Quién lo hace: 🧠 tú · ⚙️ script · 🤖 Claude Code/Codex.

1. 🧠 Abre la sección **Los enlaces de los modelos** de la guía y elige dos candidatos (filtro: nube de punta, otros modelos en la nube, funciona en la computadora).
2. 🧠 En el **laboratorio**, elige un caso, copia la pregunta y pégala en los dos chats, cada uno en una conversación nueva.
3. ⚙️ Pega las dos respuestas y haz clic en **Verificar respuestas**: `guia/assets/guia.js` compara el JSON con la referencia, en el navegador.
4. 🧠 Anota el tiempo, el costo y la versión de cada modelo y repite con una tarea de tu trabajo.
5. 🤖 (opcional) Con el pedido de arriba, la IA escribe un caso tuyo en el mismo formato; ⚙️ `python3 gerar.py` lo pone en el laboratorio.
6. 🧠 Para publicar cambios: commit + push (GitHub Pages sirve la raíz; la guía está en `/guia/`).

---

## Instalación técnica

El kit usa Python 3.9 o posterior solo para actualizar las páginas a partir de `dados/`. Las páginas se abren directamente en el navegador.

```sh
git clone https://github.com/linnoff88-dev/arckhe-uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Abre `http://localhost:8000/guia/es/`.

- **Archivos:** los destinos están en `dados/modelos.json`, los textos del laboratorio y de las etiquetas en `dados/pt.json`, `dados/en.json` y `dados/es.json`, y la referencia en `dados/casos.json`.
- **Qué hace `gerar.py`:** el texto de la guía (`guia/index.html`, `guia/en/`, `guia/es/`) se escribe a mano en el estándar ARCKHÉ AI v2. El script solo reemplaza lo que está entre las marcas `<!-- GERADO:tabela -->`, `<!-- GERADO:casos -->` y `<!-- GERADO:settings -->` (filas de la tabla, opciones del laboratorio y el JSON que lee `guia.js`).
- **Caso nuevo:** referencia en `dados/casos.json` + pregunta y nombre en los tres `dados/*.json`, en la misma posición; ejecuta `python3 gerar.py`. Si cambia la cantidad de casos, actualiza la tabla "Qué pide la pregunta" en las tres guías.
- **Prueba rápida:** en el primer caso, pega `{"total_centavos": 1250}` en la respuesta 1 y `{"total_centavos": 1000}` en la 2 → la 1 coincide, la 2 no.
- **Construir desde cero:** [PLAYBOOK.md](PLAYBOOK.md) (en portugués).

## Ruta de aprendizaje

1. Distinguir entre ejecución local, privacidad, pesos abiertos y comportamiento de rechazo.
2. Elegir un modelo local y un servicio para una tarea con una respuesta conocida.
3. Repetir el ejercicio con una tarea de tu trabajo y decidir según la calidad, el tiempo, el costo y el destino de los datos.
