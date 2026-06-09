from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
archivos_requeridos = [
    (BASE_DIR / 'reportes' / 'reporte_final.txt', 'reporte_final.txt'),
    (BASE_DIR / 'reportes' / 'resumen_por_finca.csv', 'resumen_por_finca.csv'),
    (BASE_DIR / 'reportes' / 'resumen_por_producto.csv', 'resumen_por_producto.csv'),
    (BASE_DIR / 'reportes' / 'resumen_por_zona.csv', 'resumen_por_zona.csv'),
    (BASE_DIR / 'reportes' / 'registros_para_revision.csv', 'registros_para_revision.csv'),
    (BASE_DIR / 'reportes' / 'dashboard_entrega_final.html', 'dashboard_entrega_final.html'),
    (BASE_DIR / 'reportes' / 'assets' / 'dashboard.css', 'dashboard.css'),
    (BASE_DIR / 'reportes' / 'grafico_fincas.png', 'grafico_fincas.png'),
    (BASE_DIR / 'reportes' / 'grafico_productos.png', 'grafico_productos.png'),
    (BASE_DIR / 'reportes' / 'grafico_zonas.png', 'grafico_zonas.png'),
    (BASE_DIR / 'evidencias' / 'bitacora_mejora.md', 'bitacora_mejora.md'),
    (BASE_DIR / 'entrega_final' / 'reflexion_transferencia.md', 'reflexion_transferencia.md'),
    (BASE_DIR / 'plantillas' / 'checklist_entrega_final.md', 'checklist_entrega_final.md'),
    (BASE_DIR / 'README.md', 'README.md'),
]

print('Validador de entrega final - Semana 16')
pendientes = []

for ruta, nombre in archivos_requeridos:
    if not ruta.exists():
        pendientes.append(f'No existe: {nombre}')
    elif ruta.stat().st_size < 80:
        pendientes.append(f'El archivo parece incompleto: {nombre}')

reporte = BASE_DIR / 'reportes' / 'reporte_final.txt'
if reporte.exists():
    contenido = reporte.read_text(encoding='utf-8', errors='ignore').lower()
    for palabra in ['total general', 'finca destacada', 'mejoras aplicadas', 'transferencia', 'conclusion tecnica']:
        if palabra not in contenido:
            pendientes.append(f'El reporte no incluye la seccion o palabra clave: {palabra}')

for csv_name in ['resumen_por_finca.csv', 'resumen_por_producto.csv', 'resumen_por_zona.csv']:
    ruta = BASE_DIR / 'reportes' / csv_name
    if ruta.exists():
        with open(ruta, encoding='utf-8', newline='') as archivo:
            filas = list(csv.DictReader(archivo))
            if not filas:
                pendientes.append(f'El resumen esta vacio: {csv_name}')
            for campo in ['registros', 'total', 'promedio']:
                if campo not in (filas[0].keys() if filas else []):
                    pendientes.append(f'El resumen {csv_name} no tiene la columna {campo}')

if pendientes:
    print('\nPendientes encontrados:')
    for item in pendientes:
        print('-', item)
    print('\nAjusta el proyecto antes de entregar en Moodle.')
    raise SystemExit(1)
else:
    print('Validacion completada. La entrega contiene los elementos minimos y ampliados esperados.')
