# Pruebas funcionales en Chrome real de los 3 HTML de la S15 + capturas + CSV PRUEBA_TECNICA_BOT (no son personas).
import os, sys, glob, csv, time, subprocess
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(AQUI); P = '26.12.04.W15.T15'   # WS = raíz del repositorio
HTML = os.path.join(WS, 'html'); D03 = os.path.join(WS, 'datos', 'simulados')
CAP = os.path.join(WS, 'capturas'); os.makedirs(CAP, exist_ok=True); DL = os.path.join(WS, 'descargas_prueba'); os.makedirs(DL, exist_ok=True)
PORT = 8751; OK, FAIL = [], []
def chk(n, c, extra=''):
    (OK if c else FAIL).append(n); print(('OK   ' if c else 'FALLA'), n, extra if not c else '')
f = lambda n: f'http://127.0.0.1:{PORT}/' + os.path.basename(glob.glob(os.path.join(HTML, f'*ejercicio_15_{n}_*.html'))[0])
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', HTML], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.5)
try:
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True)   # requiere Google Chrome instalado
        def nueva(w=1366, h=900):
            c = br.new_context(viewport={'width': w, 'height': h}, accept_downloads=True); pg = c.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
            return pg, errs
        # ---------- 15.1 ----------
        pg, errs = nueva(); pg.goto(f(1)); pg.wait_for_selector('#items tr')
        chk('15.1 carga sin errores JS', not errs, errs)
        chk('15.1 trece puntos', pg.locator('#items tr').count() == 13)
        pg.click('#sortear'); s1 = pg.evaluate('JSON.stringify(TAB.sorteo)'); pg.click('#sortear'); s2 = pg.evaluate('JSON.stringify(TAB.sorteo)')
        chk('15.1 sorteo reproducible con la misma semilla', s1 == s2 and len(pg.evaluate('TAB.sorteo')) == 4)
        pg.fill('#semilla', 'OTRA'); pg.click('#sortear'); chk('15.1 otra semilla cambia el sorteo', pg.evaluate('JSON.stringify(TAB.sorteo)') != s1)
        pg.fill('#nsel', '99'); pg.fill('#ngrupos', '5'); pg.click('#sortear'); chk('15.1 grupos a revisar no excede el total', pg.evaluate('TAB.sorteo.length') == 5)
        for i in range(0, 5): pg.click(f'#items button[data-i="{i}"][data-v="Sí"]')
        pg.click('#items button[data-i="5"][data-v="Parcial"]')
        chk('15.1 resumen 5 Sí, 1 Parcial, 7 No (lo no marcado cuenta No)', '5 / 13' in pg.inner_text('#resumen') and 'Parcial = 1' in pg.inner_text('#resumen') and 'No = 7' in pg.inner_text('#resumen'), pg.inner_text('#resumen'))
        chk('15.1 aria-pressed refleja la elección', pg.get_attribute('#items button[data-i="0"][data-v="Sí"]', 'aria-pressed') == 'true')
        pg.click('#agregar'); chk('15.1 no agrega grupo sin nombre', pg.evaluate('TAB.dia.length') == 0)
        pg.fill('#grupo', 'BOT_EQ01'); pg.fill('#bloq', 'prueba técnica'); pg.click('#agregar')
        chk('15.1 agrega grupo y limpia la lista', pg.evaluate('TAB.dia.length') == 1 and pg.evaluate('TAB.res.every(r=>r==="")'))
        pg.click('#ini'); time.sleep(2.2); seg = pg.evaluate('TAB.seg'); chk('15.1 cronómetro descuenta', seg <= 298, seg)
        pg.click('#pau'); a = pg.evaluate('TAB.seg'); time.sleep(1.3); chk('15.1 pausa detiene', pg.evaluate('TAB.seg') == a); pg.click('#rei'); chk('15.1 reinicia a 05:00', pg.inner_text('#reloj') == '05:00')
        with pg.expect_download() as d: pg.click('#exportar')
        ruta = os.path.join(DL, 'rev.csv'); d.value.save_as(ruta); fil = list(csv.reader(open(ruta, encoding='utf-8-sig')))
        chk('15.1 CSV tiene cabecera y 1 fila con 20 columnas', len(fil) == 2 and len(fil[0]) == 20, (len(fil), len(fil[0])))
        pg.screenshot(path=os.path.join(CAP, 'cap_15_1.png'), full_page=False)
        pg2, e2 = nueva(375, 800); pg2.goto(f(1)); pg2.wait_for_selector('#items tr'); chk('15.1 375 px sin desborde de la página', pg2.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1'))
        # ---------- 15.2 ----------
        pg, errs = nueva(); pg.goto(f(2)); pg.wait_for_selector('#modo'); chk('15.2 carga sin errores JS', not errs, errs)
        pg.click('#eval'); chk('15.2 vacío: no cumple formato', 'Falta' in pg.inner_text('#sal'))
        pg.fill('#pages', 'https://equipo01.github.io/investing-ai/'); pg.fill('#repo', 'https://github.com/equipo01/investing-ai'); pg.fill('#v1', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'); pg.fill('#m1', '52')
        pg.click('#eval'); R = pg.evaluate('window.ULT'); d_ = {x['k']: x['ok'] for x in R}
        chk('15.2 URL de Pages y repo válidas y coherentes', d_['pages_formato'] and d_['repo_formato'] and d_['coincide'])
        chk('15.2 video único de 52 min y 1080p cumple', d_['videos_url'] and d_['duracion'] and d_['resolucion'])
        chk('15.2 despliegue propio no es la línea base', d_['no_base'])
        pg.fill('#pages', 'https://mbaernestocr-tech.github.io/w14-investing-ai-linea-base/'); pg.fill('#repo', 'https://github.com/mbaernestocr-tech/w14-investing-ai-linea-base'); pg.click('#eval')
        chk('15.2 detecta que apunta a la línea base', not {x['k']: x['ok'] for x in pg.evaluate('window.ULT')}['no_base'])
        pg.fill('#pages', 'https://equipo01.github.io/investing-ai/'); pg.fill('#repo', 'https://github.com/otro/investing-ai'); pg.click('#eval')
        chk('15.2 detecta cuentas distintas', not {x['k']: x['ok'] for x in pg.evaluate('window.ULT')}['coincide'])
        pg.fill('#m1', '70'); pg.click('#eval'); chk('15.2 70 min en video único no cumple', not {x['k']: x['ok'] for x in pg.evaluate('window.ULT')}['duracion'])
        pg.select_option('#modo', '2'); chk('15.2 modo 2 muestra 2 videos', pg.locator('#v2').count() == 1)
        pg.fill('#v1', 'https://youtu.be/abcdefghijk'); pg.fill('#v2', 'https://youtu.be/abcdefghijl'); pg.click('#eval'); chk('15.2 dos videos de 20 min cumplen', {x['k']: x['ok'] for x in pg.evaluate('window.ULT')}['duracion'])
        pg.select_option('#res', '480'); pg.click('#eval'); chk('15.2 480p no cumple', not {x['k']: x['ok'] for x in pg.evaluate('window.ULT')}['resolucion'])
        for c in pg.locator('.chk').all(): c.check()
        pg.click('#eval'); chk('15.2 9 casillas marcadas cuentan', sum(1 for x in pg.evaluate('window.ULT') if x['ok']) >= 9)
        chk('15.2 estado con texto además de color', 'Cumple' in pg.inner_text('#sal') and 'Falta' in pg.inner_text('#sal'))
        with pg.expect_download() as d: pg.click('#exp')
        ruta = os.path.join(DL, 'ver.csv'); d.value.save_as(ruta); fil = list(csv.reader(open(ruta, encoding='utf-8-sig'))); chk('15.2 CSV exportado', len(fil) > 10)
        pg.screenshot(path=os.path.join(CAP, 'cap_15_2.png'), full_page=False)
        pg2, e2 = nueva(375, 800); pg2.goto(f(2)); chk('15.2 375 px sin desborde de la página', pg2.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1'))
        # ---------- 15.3 ----------
        pg, errs = nueva(); pg.goto(f(3)); pg.wait_for_selector('#cr tr'); chk('15.3 carga sin errores JS', not errs, errs)
        chk('15.3 seis criterios, pesos suman 20 pts', pg.locator('#cr tr').count() == 6 and pg.evaluate('CR.reduce((a,c)=>a+c[2],0)') == 20 and pg.evaluate('CR.reduce((a,c)=>a+c[1],0)') == 100)
        pg.select_option('#niv', '100'); pg.click('#apl'); chk('15.3 todo Excelente = 20.00', pg.inner_text('#nota') == '20.00', pg.inner_text('#nota'))
        pg.select_option('#niv', '50'); pg.click('#apl'); chk('15.3 todo Regular = 10.00', pg.inner_text('#nota') == '10.00')
        pg.select_option('#niv', '25'); pg.click('#apl'); chk('15.3 todo Insuficiente = 5.00', pg.inner_text('#nota') == '5.00')
        pg.evaluate("document.getElementById('r0').value=100;document.getElementById('r0').dispatchEvent(new Event('input'))"); chk('15.3 slider recalcula (4 + 11×0,25=...)', abs(pg.evaluate('ST.nota') - (4 + (20 - 4) * .25)) < 0.01, pg.evaluate('ST.nota'))
        pg.click('#ag'); chk('15.3 no guarda sin equipo', pg.evaluate('ST.lista.length') == 0)
        pg.fill('#eq', 'BOT_EQ01'); pg.click('#ag'); chk('15.3 guarda equipo', pg.evaluate('ST.lista.length') == 1)
        with pg.expect_download() as d: pg.click('#ex')
        ruta = os.path.join(DL, 'rub.csv'); d.value.save_as(ruta); fil = list(csv.reader(open(ruta, encoding='utf-8-sig'))); chk('15.3 CSV con 9 columnas', len(fil) == 2 and len(fil[0]) == 9, len(fil[0]))
        pg.select_option('#niv', '75'); pg.click('#apl'); pg.screenshot(path=os.path.join(CAP, 'cap_15_3.png'), full_page=False)
        pg2, e2 = nueva(375, 800); pg2.goto(f(3)); chk('15.3 375 px sin desborde de la página', pg2.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1'))
        br.close()
finally:
    srv.terminate()
# CSV BOT (rotulado) para probar el pipeline del notebook
import random; random.seed(15)
CRIT = ['demo', 'repo_actions', 'arquitectura_codigo', 'aplicacion_curso', 'video', 'informe']; PTS = [4, 3, 4, 4, 3, 2]
with open(os.path.join(D03, P + '_notas_proyecto_final_PRUEBA_TECNICA_BOT.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh); w.writerow(['equipo', 'origen', 'evaluador'] + [c + '_logro_pct' for c in CRIT])
    for e in range(1, 6):
        base = random.choice([55, 65, 75, 85])
        for ev in ['docente', 'par_1', 'par_2']:
            w.writerow([f'BOT_EQ0{e}', 'PRUEBA_TECNICA_BOT', ev] + [max(0, min(100, base + random.choice([-15, -10, -5, 0, 5, 10]) + (10 if ev != 'docente' else 0))) for _ in CRIT])
print(f'\nRESULTADO: {len(OK)}/{len(OK) + len(FAIL)} OK', 'FALLAS:' if FAIL else '', FAIL)
sys.exit(1 if FAIL else 0)
