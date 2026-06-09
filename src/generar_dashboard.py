from pathlib import Path
import csv
import html

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / 'reportes'
ASSETS_DIR = REPORTS_DIR / 'assets'
DASHBOARD_FILE = REPORTS_DIR / 'dashboard_entrega_final.html'
CSS_FILE = ASSETS_DIR / 'dashboard.css'
RESUMEN_FINCAS_FILE = REPORTS_DIR / 'resumen_por_finca.csv'
RESUMEN_PRODUCTOS_FILE = REPORTS_DIR / 'resumen_por_producto.csv'
RESUMEN_ZONAS_FILE = REPORTS_DIR / 'resumen_por_zona.csv'
REVISION_FILE = REPORTS_DIR / 'registros_para_revision.csv'

REAL_IMAGE_URL = 'https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1600&q=85'


def leer_resumen(ruta, clave):
    if not ruta.exists():
        raise FileNotFoundError(f'No existe el archivo requerido: {ruta}. Ejecuta primero python src/main.py')
    with open(ruta, encoding='utf-8', newline='') as archivo:
        return [dict(row) for row in csv.DictReader(archivo)]


def leer_csv(ruta):
    if not ruta.exists():
        return []
    with open(ruta, encoding='utf-8', newline='') as archivo:
        return [dict(row) for row in csv.DictReader(archivo)]


def tabla_html(filas, columnas):
    encabezado = ''.join(f'<th>{html.escape(titulo)}</th>' for _, titulo in columnas)
    cuerpo = []
    for fila in filas:
        celdas = ''.join(f'<td>{html.escape(str(fila.get(campo, "")))}</td>' for campo, _ in columnas)
        cuerpo.append(f'<tr>{celdas}</tr>')
    return f'<table><thead><tr>{encabezado}</tr></thead><tbody>{"".join(cuerpo)}</tbody></table>'


def barra(label, value, max_value):
    porcentaje = 0 if max_value == 0 else round((value / max_value) * 100, 2)
    return f'''
    <div class="bar-row">
      <div class="bar-meta"><span>{html.escape(label)}</span><strong>{value}</strong></div>
      <div class="bar-track"><div class="bar-fill" style="width: {porcentaje}%"></div></div>
    </div>
    '''


def generar_dashboard():
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    fincas = leer_resumen(RESUMEN_FINCAS_FILE, 'finca')
    productos = leer_resumen(RESUMEN_PRODUCTOS_FILE, 'producto')
    zonas = leer_resumen(RESUMEN_ZONAS_FILE, 'zona')
    revision = leer_csv(REVISION_FILE)

    for grupo in (fincas, productos, zonas):
        grupo.sort(key=lambda row: int(float(row['total'])), reverse=True)

    total_general = sum(int(float(row['total'])) for row in fincas)
    total_registros = sum(int(float(row['registros'])) for row in fincas)
    finca_destacada = fincas[0]
    producto_destacado = productos[0]
    zona_destacada = zonas[0]
    max_finca = int(float(finca_destacada['total']))

    css = '''
:root {
  --bg: #08111f;
  --panel: rgba(255,255,255,.095);
  --panel-strong: rgba(255,255,255,.145);
  --text: #f8fafc;
  --muted: #b8c2d8;
  --line: rgba(255,255,255,.16);
  --accent: #52e2b7;
  --accent-2: #5db8ff;
  --warn: #ffd166;
  --danger: #ff7a90;
  --shadow: 0 24px 80px rgba(0,0,0,.36);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: var(--text);
  background:
    radial-gradient(circle at top left, rgba(82,226,183,.28), transparent 36rem),
    radial-gradient(circle at top right, rgba(93,184,255,.24), transparent 36rem),
    linear-gradient(145deg, #07101f 0%, #0d182b 50%, #09111d 100%);
  min-height: 100vh;
}
.hero {
  position: relative;
  overflow: hidden;
  min-height: 430px;
  display: grid;
  place-items: end start;
  padding: 70px 8vw;
  isolation: isolate;
}
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(8,17,31,.96) 0%, rgba(8,17,31,.78) 46%, rgba(8,17,31,.36) 100%), var(--hero-image);
  background-size: cover;
  background-position: center;
  z-index: -2;
}
.hero::after {
  content: "";
  position: absolute;
  inset: auto 8vw 0 8vw;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,.5), transparent);
}
.badge {
  display: inline-flex;
  gap: .55rem;
  align-items: center;
  padding: .55rem .9rem;
  border: 1px solid var(--line);
  border-radius: 999px;
  background: rgba(255,255,255,.08);
  color: var(--accent);
  font-weight: 700;
  letter-spacing: .02em;
}
h1 { font-size: clamp(2.4rem, 5vw, 5.8rem); line-height: .96; margin: 1.1rem 0; max-width: 1000px; }
.hero p { max-width: 780px; color: var(--muted); font-size: 1.15rem; line-height: 1.75; }
.container { width: min(1180px, calc(100% - 32px)); margin: 0 auto; padding: 42px 0 72px; }
.metrics { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; margin-top: -76px; position: relative; z-index: 3; }
.card, .panel {
  border: 1px solid var(--line);
  border-radius: 28px;
  background: linear-gradient(180deg, var(--panel-strong), var(--panel));
  backdrop-filter: blur(18px);
  box-shadow: var(--shadow);
}
.card { padding: 24px; min-height: 150px; }
.card span { color: var(--muted); font-weight: 700; text-transform: uppercase; font-size: .74rem; letter-spacing: .12em; }
.card strong { display: block; font-size: clamp(2rem, 4vw, 3.2rem); margin-top: .7rem; }
.card p { margin: .5rem 0 0; color: var(--muted); }
.grid { display: grid; grid-template-columns: 1.15fr .85fr; gap: 22px; margin-top: 24px; }
.panel { padding: 28px; overflow: hidden; }
.panel h2 { margin: 0 0 18px; font-size: 1.35rem; }
.panel p { color: var(--muted); line-height: 1.65; }
.bar-row { margin: 16px 0; }
.bar-meta { display: flex; justify-content: space-between; gap: 1rem; margin-bottom: 8px; color: var(--muted); }
.bar-meta strong { color: var(--text); }
.bar-track { height: 12px; background: rgba(255,255,255,.09); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: inherit; background: linear-gradient(90deg, var(--accent), var(--accent-2)); }
table { width: 100%; border-collapse: collapse; overflow: hidden; border-radius: 18px; }
th, td { padding: 14px 12px; text-align: left; border-bottom: 1px solid rgba(255,255,255,.1); }
th { color: var(--accent); background: rgba(255,255,255,.06); font-size: .78rem; text-transform: uppercase; letter-spacing: .08em; }
td { color: #eef3ff; }
.footer-note { margin-top: 24px; padding: 18px 20px; border-left: 4px solid var(--accent); background: rgba(82,226,183,.09); border-radius: 18px; color: var(--muted); }
@media (max-width: 920px) { .metrics { grid-template-columns: repeat(2, minmax(0, 1fr)); } .grid { grid-template-columns: 1fr; } }
@media (max-width: 560px) { .hero { padding: 48px 22px; } .metrics { grid-template-columns: 1fr; margin-top: 20px; } }
'''
    CSS_FILE.write_text(css, encoding='utf-8')

    barras = ''.join(barra(row['finca'], int(float(row['total'])), max_finca) for row in fincas)
    tabla_productos = tabla_html(productos, [('producto', 'Producto'), ('registros', 'Registros'), ('total', 'Total'), ('promedio', 'Promedio')])
    tabla_zonas = tabla_html(zonas, [('zona', 'Zona'), ('registros', 'Registros'), ('total', 'Total'), ('promedio', 'Promedio')])
    revision_rows = revision[:8]
    tabla_revision = tabla_html(revision_rows, [('numero_fila', 'Fila'), ('fecha', 'Fecha'), ('finca', 'Finca'), ('producto', 'Producto'), ('cantidad', 'Cantidad')]) if revision_rows else '<p>No se encontraron registros para revision.</p>'

    html_content = f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Dashboard Semana 16 - Entrega final</title>
  <link rel="stylesheet" href="assets/dashboard.css">
</head>
<body style="--hero-image: url('{REAL_IMAGE_URL}')">
  <header class="hero">
    <div>
      <span class="badge">Semana 16 - Entrega final validada</span>
      <h1>Reporte rural con mejora continua y transferencia del aprendizaje</h1>
      <p>Dashboard visual generado a partir de datos reales del archivo CSV del proyecto. Resume produccion validada, registros para revision, resultados por finca y lectura tecnica para una entrega final reproducible.</p>
    </div>
  </header>

  <main class="container">
    <section class="metrics">
      <article class="card"><span>Registros validos</span><strong>{total_registros}</strong><p>Entradas usadas para el analisis final.</p></article>
      <article class="card"><span>Total general</span><strong>{total_general}</strong><p>Suma de cantidades validadas.</p></article>
      <article class="card"><span>Finca lider</span><strong>{html.escape(finca_destacada['finca'])}</strong><p>{finca_destacada['total']} unidades acumuladas.</p></article>
      <article class="card"><span>Revision</span><strong>{len(revision)}</strong><p>Registros separados por cantidad cero o dato incompleto.</p></article>
    </section>

    <section class="grid">
      <article class="panel">
        <h2>Produccion total por finca</h2>
        {barras}
      </article>
      <article class="panel">
        <h2>Lectura tecnica</h2>
        <p>La finca con mayor produccion validada fue <strong>{html.escape(finca_destacada['finca'])}</strong>. El producto con mayor volumen fue <strong>{html.escape(producto_destacado['producto'])}</strong> y la zona con mayor acumulado fue <strong>{html.escape(zona_destacada['zona'])}</strong>.</p>
        <p>La separacion de registros para revision mejora la calidad de datos porque evita sumar cantidades no validas al resultado final.</p>
      </article>
    </section>

    <section class="grid">
      <article class="panel"><h2>Resumen por producto</h2>{tabla_productos}</article>
      <article class="panel"><h2>Resumen por zona</h2>{tabla_zonas}</article>
    </section>

    <section class="panel" style="margin-top: 22px;">
      <h2>Registros para revision</h2>
      {tabla_revision}
      <div class="footer-note">Conclusion: la entrega final no solo genera un reporte; tambien evidencia validacion, trazabilidad, documentacion y transferencia del aprendizaje a nuevos contextos.</div>
    </section>
  </main>
</body>
</html>
'''
    DASHBOARD_FILE.write_text(html_content, encoding='utf-8')
    print(f'Dashboard generado en: {DASHBOARD_FILE}')


if __name__ == '__main__':
    generar_dashboard()
