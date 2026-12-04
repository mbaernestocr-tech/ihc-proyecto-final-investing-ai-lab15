# Diccionario de datos

| Archivo | Qué es | Columnas |
|---|---|---|
| `26.12.04.W15.T15_rubrica_proyecto_final_IHC.csv` y `.json` | Rúbrica de 20 puntos del proyecto final | clave, criterio, peso_pct, puntos y los cuatro niveles (100, 75, 50 y 25 %) |
| `26.12.04.W15.T15_plantilla_mediciones_antes_despues.csv` | Plantilla para registrar CLS y LCP antes y después de una mejora (3 repeticiones) | pagina, metrica, repeticion, antes, despues, unidad, fecha, equipo_y_red |
| `26.12.04.W15.T15_plantilla_hallazgos_evaluacion.csv` | Plantilla vacía para registrar hallazgos de usabilidad y accesibilidad | id, modulo, metodo, heuristica_o_criterio, descripcion, severidad_0_4, evidencia, correccion, verificado |
| `simulados/26.12.04.W15.T15_notas_proyecto_final_PRUEBA_TECNICA_BOT.csv` | **Datos de robot** para probar el notebook. No son equipos reales ni notas reales | equipo, origen, evaluador, y un logro (%) por criterio |

Los archivos `*_PRUEBA_TECNICA_BOT.csv` los generó un script (`scripts/test_s15.py`): no se interpretan como datos de personas.
