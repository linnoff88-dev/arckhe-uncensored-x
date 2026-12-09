# Uncensored X

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

[![Uncensored X](guia/assets/hero.jpg)](https://inematds.github.io/uncensored-x/guia/es/)

[Abrir la guía y el laboratorio](https://inematds.github.io/uncensored-x/guia/es/)

## Qué es

Uncensored X reúne los 14 modelos de la comparativa en un catálogo con enlaces y ofrece un laboratorio para evaluar dos respuestas a la misma tarea. Cuatro ejercicios de texto verifican una salida JSON comparándola con el resultado esperado. El laboratorio se ejecuta en el navegador y puedes pegar las respuestas de los modelos que quieras comparar.

En la comparativa, la variante alojada de DeepSeek V4.1 Flash aprobó 51 de 53 pruebas, mientras que Gemma 4 12B y Qwen 3.8 27B aprobaron 47 de 53 cada uno. Estas cifras corresponden a las condiciones y los criterios de evaluación de la prueba presentada. La guía indica qué enlaces llevan a versiones base y cuáles a familias de modelos.

## El proceso, de principio a fin

1. Abre la sección **Enlaces de los 14 modelos** y elige dos candidatos.
2. Copia el mismo enunciado en ambos chats. Usa una conversación nueva en cada uno.
3. Pega las dos respuestas en el laboratorio y presiona **Verificar respuestas**.
4. Compara qué tan correctas son las respuestas y anota por separado el tiempo, el costo y la versión del modelo.

## Instalación técnica

El kit usa Python 3.9 o posterior para generar páginas estáticas. Puedes abrir las páginas existentes directamente en el navegador.

```sh
git clone https://github.com/inematds/uncensored-x.git
cd uncensored-x
python3 gerar.py
python3 -m http.server 8000
```

Abre `http://localhost:8000/guia/`. Los destinos de los enlaces están en `dados/modelos.json`, los textos en `dados/pt.json`, `dados/en.json` y `dados/es.json`, y las respuestas esperadas en `dados/casos.json`. Si modificas un caso, actualiza el enunciado en los tres idiomas y vuelve a generar las páginas.

## Ruta de aprendizaje

1. Distinguir entre ejecución local, privacidad, pesos abiertos y comportamiento de rechazo.
2. Elegir un modelo local y un servicio para una tarea con una respuesta conocida.
3. Repetir el ejercicio con una tarea de tu trabajo y decidir según la calidad, el tiempo, el costo y el destino de los datos.