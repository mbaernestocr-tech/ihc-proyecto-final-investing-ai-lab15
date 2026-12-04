# %% [markdown]
# # Sesión 15 · IHC · Análisis de las notas del proyecto final de Investing AI
# **Curso:** Interacción Hombre-Computador · UNMSM-FISI · 2026-II · **Docente:** Prof. Ernesto D. Cancho-Rodríguez
# 
# **Objetivo:** consolidar la calificación del docente y la de los pares con la rúbrica de 20 puntos, medir el acuerdo entre evaluadores, detectar sesgo de pares y exportar las notas finales.
# 
# > ⚠️ **Datos de prueba.** El CSV de este notebook es `PRUEBA_TECNICA_BOT`: lo generó un script para probar el pipeline. **No son estudiantes ni notas reales.** Sustituya el archivo por el que exporta el ejercicio 15.3 para usarlo de verdad.

# %% [markdown]
# ## 1. Configuración

# %%
import pandas as pd, numpy as np, matplotlib.pyplot as plt, os
ARCHIVO = next((r for r in ('26.12.04.W15.T15_notas_proyecto_final_PRUEBA_TECNICA_BOT.csv', '../datos/simulados/26.12.04.W15.T15_notas_proyecto_final_PRUEBA_TECNICA_BOT.csv') if __import__('os').path.exists(r)), '26.12.04.W15.T15_notas_proyecto_final_PRUEBA_TECNICA_BOT.csv')   # en Colab: súbalo con el panel de archivos o con files.upload()
if not os.path.exists(ARCHIVO):
    try:
        from google.colab import files
        print('Suba el CSV exportado del ejercicio 15.3'); files.upload()
    except ImportError:
        raise SystemExit('No se encontró ' + ARCHIVO)
CRIT = {'demo':4, 'repo_actions':3, 'arquitectura_codigo':4, 'aplicacion_curso':4, 'video':3, 'informe':2}   # puntos máximos; suman 20
assert sum(CRIT.values()) == 20
df = pd.read_csv(ARCHIVO, encoding='utf-8-sig')
print(df.shape, '| origen:', df['origen'].unique())
print(df.head().to_string())

# %% [markdown]
# ## 2. Nota de cada evaluación (sobre 20)
# Nota = Σ (logro % / 100 × puntos del criterio).

# %%
for c, pts in CRIT.items():
    df[c + '_pts'] = df[c + '_logro_pct'] / 100 * pts
df['nota'] = df[[c + '_pts' for c in CRIT]].sum(axis=1).round(2)
tabla = df.pivot_table(index='equipo', columns='evaluador', values='nota')
print(tabla.round(2).to_string())

# %% [markdown]
# ## 3. Acuerdo entre evaluadores (ICC de un factor, ICC(1))
# Mide qué parte de la variación de las notas se debe a diferencias reales entre equipos y no al evaluador. ICC cercano a 1 = acuerdo alto; cercano a 0 = las notas casi no distinguen equipos.

# %%
def icc1(m):
    m = np.asarray(m, float); n, k = m.shape
    gm = m.mean(); msb = k * ((m.mean(axis=1) - gm) ** 2).sum() / (n - 1)
    msw = ((m - m.mean(axis=1, keepdims=True)) ** 2).sum() / (n * (k - 1))
    return (msb - msw) / (msb + (k - 1) * msw)
val = icc1(tabla.values)
nivel = 'alto' if val >= .75 else 'moderado' if val >= .5 else 'bajo'
print(f'ICC(1) = {val:.2f}  ->  acuerdo {nivel}  (n = {tabla.shape[0]} equipos, k = {tabla.shape[1]} evaluadores)')

# %% [markdown]
# ## 4. Sesgo de pares
# Se compara a cada par con el docente: una diferencia media positiva indica **inflado** (el par pone más nota que el docente).

# %%
pares = [c for c in tabla.columns if c.startswith('par')]
sesgo = pd.DataFrame({p: tabla[p] - tabla['docente'] for p in pares})
print(sesgo.round(2)); print('\nDiferencia media (par - docente):'); print(sesgo.mean().round(2))
inflado = sesgo.values.mean()
print(f'\nSesgo medio de pares: {inflado:+.2f} puntos', '-> hay inflado' if inflado > 1 else '-> sin inflado relevante (umbral 1 punto)')

# %% [markdown]
# ## 5. Nota final por equipo
# Propuesta: 70 % docente + 30 % promedio de pares. **El docente decide si aplica el aporte de los pares y su peso.**

# %%
W_DOC = 0.70
final = pd.DataFrame({'docente': tabla['docente'], 'pares': tabla[pares].mean(axis=1)})
final['nota_final'] = (W_DOC * final['docente'] + (1 - W_DOC) * final['pares']).round(2)
final = final.sort_values('nota_final', ascending=False); print(final.round(2).to_string())

# %% [markdown]
# ## 6. Perfil por criterio (media de todos los evaluadores)

# %%
medias = pd.Series({c: (df[c + '_logro_pct'].mean()) for c in CRIT}).sort_values()
fig, ax = plt.subplots(figsize=(7, 3.2)); ax.barh(medias.index, medias.values, color=['#ffb8d1', '#ffc9a3', '#fff3bf', '#d4f3e2', '#d6eafd', '#e4defc'])
ax.set_xlim(0, 100); ax.set_xlabel('Logro medio (%)'); ax.set_title('Logro medio por criterio (datos PRUEBA_TECNICA_BOT)')
for i, v in enumerate(medias.values): ax.text(v + 1, i, f'{v:.0f}', va='center')
plt.tight_layout(); plt.savefig('fig_15_logro_criterios.png', dpi=130); plt.show()

# %% [markdown]
# ## 7. Notas por equipo y evaluador

# %%
fig, ax = plt.subplots(figsize=(7, 3.4)); x = np.arange(len(tabla)); w = 0.25
for i, (col, color) in enumerate(zip(tabla.columns, ['#d6eafd', '#d4f3e2', '#ffe4d0'])):
    ax.bar(x + (i - 1) * w, tabla[col], w, label=col, color=color, edgecolor='#27408b')
ax.set_xticks(x); ax.set_xticklabels(tabla.index, rotation=0); ax.set_ylim(0, 20); ax.set_ylabel('Nota /20'); ax.legend(); ax.set_title('Notas por equipo y evaluador (BOT)')
plt.tight_layout(); plt.savefig('fig_15_notas_equipos.png', dpi=130); plt.show()

# %% [markdown]
# ## 8. Exportar para el SUM

# %%
salida = final.reset_index()
salida.to_csv('notas_finales_proyecto_IHC_BOT.csv', index=False, encoding='utf-8-sig')
try:
    salida.to_excel('notas_finales_proyecto_IHC_BOT.xlsx', index=False); print('Excel y CSV exportados')
except Exception as e:
    print('CSV exportado; Excel no disponible:', e)

# %% [markdown]
# ## Límites
# - Los datos son de prueba; los números no dicen nada sobre ningún equipo real.
# - Con 3 evaluadores por equipo el ICC es una estimación gruesa.
# - La ponderación 70/30 es una propuesta, no una regla del sílabo.