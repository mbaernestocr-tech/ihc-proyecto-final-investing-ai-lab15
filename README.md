# Proyecto final de IHC: Investing AI desplegado con GitHub Pages y Actions — Laboratorio 15

[![Licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Demo en GitHub Pages](https://img.shields.io/badge/demo-GitHub%20Pages-0c4a8a.svg)](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/)
[![Pruebas del laboratorio](https://img.shields.io/badge/pruebas%20en%20Chrome-39%2F39-1B7E34.svg)](scripts/test_s15.py)

## Pruébelo en línea

**[Abrir la portada del laboratorio](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/)** · [índice de los ejercicios](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/html/)

| Ejercicio (se abre en línea) | Qué hace |
|---|---|
| [15.1 · Tablero de revisión de avances y sorteo](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/html/ejercicio_15_1_tablero_revision_avances.html) | La lista corta de 13 puntos con Sí, Parcial y No, un cronómetro de 5 minutos y un sorteo reproducible de grupos y componentes; exporta un CSV del día. |
| [15.2 · Verificador de la entrega final](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/html/ejercicio_15_2_verificador_entrega_final.html) | Valida el formato de las URL de Pages, repositorio y YouTube, que sean de la misma cuenta y no apunten a la línea base, la duración y resolución del video y una lista de verificación; exporta un CSV. |
| [15.3 · Rúbrica del proyecto final (20 puntos)](https://mbaernestocr-tech.github.io/ihc-proyecto-final-investing-ai-lab15/html/ejercicio_15_3_rubrica_proyecto_final.html) | Calcula la nota esperada con seis criterios mediante deslizadores y muestra qué evidencia falta; exporta un CSV. |

| 15.1 Tablero de revisión | 15.2 Verificador de entrega | 15.3 Rúbrica |
|---|---|---|
| ![Ejercicio 15.1 con la lista corta y los botones Sí, Parcial y No](capturas/cap_15_1.png) | ![Ejercicio 15.2 con el verificador de URL y la lista de verificación](capturas/cap_15_2.png) | ![Ejercicio 15.3 con la rúbrica y deslizadores por criterio](capturas/cap_15_3.png) |

**Línea base del curso (el sistema que cada equipo copia y personaliza):** [sitio desplegado](https://mbaernestocr-tech.github.io/w14-investing-ai-linea-base/) · [repositorio](https://github.com/mbaernestocr-tech/w14-investing-ai-linea-base).
**Fecha de entrega del proyecto final (con el video expositivo):** miércoles 9 de diciembre de 2026, 23:59.

**ES** · Material práctico del Tema 15 del curso de Interacción Hombre-Computador: tres ejercicios HTML + JavaScript para preparar la revisión de avances, verificar la entrega final y estimar la nota con la rúbrica; un notebook que consolida notas de docente y pares (ICC y sesgo de pares); cinco diagramas UML; ocho prompts XML; y la guía, la especificación del proyecto final y la presentación en PDF. El eje es el «Sistema Web Integrado Ernesto Investing AI»: cada equipo toma la línea base, la despliega con GitHub Pages y GitHub Actions, la evalúa y la mejora (usabilidad y accesibilidad), prototipa módulos nuevos en Figma Make antes de programarlos con Claude Code u OpenAI Codex, y expone el resultado en un video propio.

**EN** · Hands-on material for Lab 15 of the Human-Computer Interaction course, *From prototype to final project*: three HTML + JavaScript exercises to prepare the progress review, check the final delivery and estimate the grade with the rubric; a notebook that combines instructor and peer grades (ICC and peer bias); five UML diagrams; eight XML prompts; and the guide, the final-project specification and the slides as PDF. The common case is "Ernesto Investing AI": each team copies the baseline, deploys it with GitHub Pages and GitHub Actions, evaluates and improves it, prototypes new modules in Figma Make before coding them with Claude Code or OpenAI Codex, and presents the result in its own video.

FISI-UNMSM, 2026-II, Semana 15, por Ernesto D. Cancho-Rodríguez. Continúa el [Laboratorio 14](https://github.com/mbaernestocr-tech/ihc-modelos-conceptuales-lab14).

## Contenido

| Carpeta | Qué contiene |
|---|---|
| [`html/`](html/) | Los tres ejercicios y su `index.html`; se abren sin instalación |
| [`notebooks/`](notebooks/) | Notebook ejecutado y su versión `.py` |
| [`figuras/`](figuras/) | Las dos figuras que produce el notebook |
| [`datos/`](datos/) | Rúbrica (CSV y JSON), plantillas CSV de hallazgos y mediciones, diccionario; `datos/simulados/` contiene datos de robot |
| [`diagramas/`](diagramas/) | Cinco diagramas UML renderizados (`.png`) y su fuente (`.puml`), con cuerpos blancos |
| [`guias/`](guias/) | Solo PDF: guía de laboratorio, especificación del proyecto final y lista corta de revisión |
| [`presentacion/`](presentacion/) | Solo PDF: presentación de la sesión |
| [`prompts-eslbhp/`](prompts-eslbhp/) | Ocho prompts XML y el maestro |
| [`capturas/`](capturas/) | Capturas propias de los tres ejercicios |
| [`scripts/`](scripts/) | Pruebas en Chrome (Playwright) |

## Qué se entrega en el proyecto final

Demo desplegada (URL de GitHub Pages), repositorio público con Actions, uno o varios videos en YouTube en español (uno de 45 a 60 minutos o de 2 a 3 de unos 20 minutos; 1080p recomendado, 720p mínimo), la PPT, el código y el informe final. El video no se genera con IA: los integrantes hablan y operan la web. Guion: PPT inicial, demo, arquitectura y código en el IDE, despliegue, y PPT final con el análisis de lo aplicado del curso. Detalle en [`guias/`](guias/).

### Rúbrica (20 puntos)

| Criterio | Peso | Puntos |
|---|---|---|
| Demo desplegada | 20 % | 4 |
| Repositorio y Actions | 15 % | 3 |
| Arquitectura y código | 20 % | 4 |
| Aplicación de los temas del curso | 20 % | 4 |
| Video | 15 % | 3 |
| Informe final | 10 % | 2 |
| **Total** | **100 %** | **20** |

Los datos de la rúbrica están en [`datos/`](datos/) en CSV y en JSON.

## Cómo tomar la línea base como escenario de su versión

1. Abra el [sitio de la línea base](https://mbaernestocr-tech.github.io/w14-investing-ai-linea-base/) y el [repositorio](https://github.com/mbaernestocr-tech/w14-investing-ai-linea-base); no los modifique.
2. Haga su copia (*fork* o repositorio nuevo), actívele Pages y Actions y ejecute la primera actualización.
3. Evalúe un módulo con un método del curso, registre hallazgos con la plantilla de [`datos/`](datos/) y mida el antes.
4. Prototipe el módulo nuevo en Figma Make, programe con Claude Code u OpenAI Codex, mida el después y declare los prompts.
5. Verifique su entrega con el ejercicio 15.2 y grabe el video.

Los pasos completos están en la [guía de laboratorio](guias/Guia_Lab_15_Proyecto_Final_Investing_AI.pdf).

## Notebook

[`notebooks/`](notebooks/) consolida las notas del docente (70 %) y de los pares (30 %), calcula el acuerdo entre evaluadores (ICC) y el sesgo de pares. Lee `datos/simulados/` y produce [`figuras/`](figuras/). Con los datos de robot **no dice nada sobre ningún equipo real**: sustituya el CSV por el que exporta el ejercicio 15.3.

## Diagramas UML

| Diagrama | Imagen | Código |
|---|---|---|
| Componentes | [PNG](diagramas/S15_UML_componentes.png) | [`.puml`](diagramas/S15_UML_componentes.puml) |
| Secuencia | [PNG](diagramas/S15_UML_secuencia.png) | [`.puml`](diagramas/S15_UML_secuencia.puml) |
| Clases | [PNG](diagramas/S15_UML_clases.png) | [`.puml`](diagramas/S15_UML_clases.puml) |
| Actividades | [PNG](diagramas/S15_UML_actividades.png) | [`.puml`](diagramas/S15_UML_actividades.puml) |
| Casos de uso | [PNG](diagramas/S15_UML_casos_uso.png) | [`.puml`](diagramas/S15_UML_casos_uso.puml) |

![Componentes](diagramas/S15_UML_componentes.png)

![Secuencia](diagramas/S15_UML_secuencia.png)

![Clases](diagramas/S15_UML_clases.png)

![Actividades](diagramas/S15_UML_actividades.png)

![Casos de uso](diagramas/S15_UML_casos_uso.png)

## Prompts ESLBHP

- `ESLBHP_P01_Planificar_la_expansion_de_la_linea_base_hacia_el_.xml`
- `ESLBHP_P02_Evaluar_un_modulo_con_un_metodo_del_curso_y_docume.xml`
- `ESLBHP_P03_Disenar_un_prototipo_en_Figma_Make_para_un_modulo_.xml`
- `ESLBHP_P04_Programar_el_modulo_nuevo_siguiendo_la_receta_de_l.xml`
- `ESLBHP_P05_Diagnosticar_GitHub_Pages_y_GitHub_Actions.xml`
- `ESLBHP_P06_Medir_antes_y_despues_y_redactar_el_informe.xml`
- `ESLBHP_P07_Guion_y_ensayo_del_video_de_exposicion.xml`
- `ESLBHP_P08_Simulador_de_ronda_de_preguntas_sobre_el_proyecto.xml`
- `ESLBHP_Semana15_Proyecto_Final_MAESTRO.xml`

## Cómo ejecutarlo

```bash
git clone https://github.com/mbaernestocr-tech/ihc-proyecto-final-investing-ai-lab15.git
cd ihc-proyecto-final-investing-ai-lab15
python -m http.server 8000                 # http://127.0.0.1:8000
pip install -r requirements.txt
cd notebooks && jupyter lab                # lee ../datos/simulados
```

Pruebas (requiere Google Chrome): `python scripts/test_s15.py`. Atención: regenera `datos/simulados/` y las capturas.

## Alcance y advertencias

- Material **educativo**. Los precios de Investing AI son **sintéticos** o tienen fecha de cierre; nada es asesoría de inversión.
- Los archivos `*_PRUEBA_TECNICA_BOT.csv` los generó un robot: **no son datos de personas y no se interpretan**.
- No se han hecho pruebas con participantes ni con lector de pantalla; no se probó en Edge, Firefox ni en un teléfono físico; el notebook se ejecutó en Python local, no en Google Colab.
- Los prompts no se han evaluado en un asistente.
- Parte del código y de los textos se elaboró con asistencia de IA generativa (Claude, de Anthropic); el autor responde por el contenido.

## Licencia y cita

© 2026 Ernesto D. Cancho-Rodríguez. [CC BY 4.0](LICENSE). Para citar: [`CITATION.cff`](CITATION.cff).
