from pathlib import Path
import csv
from collections import defaultdict
from datetime import datetime

# SEMANA 16 - PRACTICA GUIADA DE CIERRE
# Version corregida para entrega final.
# Corrige rutas, nombres de columnas, validacion de registros y guardado del reporte.

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / 'data' / 'produccion_final.csv'
REPORTS_DIR = BASE_DIR / 'reportes'
REPORT_FILE = REPORTS_DIR / 'reporte_final.txt'
RESUMEN_FINCAS_FILE = REPORTS_DIR / 'resumen_por_finca.csv'
RESUMEN_PRODUCTOS_FILE = REPORTS_DIR / 'resumen_por_producto.csv'
RESUMEN_ZONAS_FILE = REPORTS_DIR / 'resumen_por_zona.csv'
REVISION_FILE = REPORTS_DIR / 'registros_para_revision.csv'

COLUMNAS_REQUERIDAS = {'fecha', 'finca', 'producto', 'cantidad', 'unidad', 'zona', 'observacion'}


def cargar_datos(ruta):
    if not ruta.exists():
        raise FileNotFoundError(f'No se encontro el archivo de datos: {ruta}')

    registros = []
    with open(ruta, encoding='utf-8', newline='') as archivo:
        lector = csv.DictReader(archivo)
        columnas = set(lector.fieldnames or [])
        faltantes = COLUMNAS_REQUERIDAS - columnas
        if faltantes:
            raise ValueError(f'El CSV no tiene las columnas requeridas: {", ".join(sorted(faltantes))}')

        for numero_fila, fila in enumerate(lector, start=2):
            registro = {clave: (valor or '').strip() for clave, valor in fila.items()}
            registro['numero_fila'] = numero_fila
            try:
                registro['cantidad'] = int(registro['cantidad'])
            except ValueError:
                registro['cantidad'] = None
                registro['observacion'] = (registro['observacion'] + ' | cantidad no numerica').strip(' |')
            registros.append(registro)
    return registros


def es_registro_valido(registro):
    campos_base = ['fecha', 'finca', 'producto', 'unidad', 'zona']
    if any(not registro.get(campo) for campo in campos_base):
        return False
    if registro.get('cantidad') is None:
        return False
    if registro['cantidad'] <= 0:
        return False
    return True


def separar_registros(registros):
    validos = [registro for registro in registros if es_registro_valido(registro)]
    revision = [registro for registro in registros if not es_registro_valido(registro)]
    return validos, revision


def calcular_totales(registros, campo):
    totales = defaultdict(int)
    conteos = defaultdict(int)
    for registro in registros:
        clave = registro[campo]
        totales[clave] += registro['cantidad']
        conteos[clave] += 1
    return {
        clave: {'total': total, 'registros': conteos[clave], 'promedio': round(total / conteos[clave], 2)}
        for clave, total in sorted(totales.items())
    }


def guardar_resumen(ruta, resumen, nombre_columna):
    with open(ruta, 'w', encoding='utf-8', newline='') as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=[nombre_columna, 'registros', 'total', 'promedio'])
        escritor.writeheader()
        for clave, datos in resumen.items():
            escritor.writerow({
                nombre_columna: clave,
                'registros': datos['registros'],
                'total': datos['total'],
                'promedio': datos['promedio'],
            })


def guardar_registros_revision(ruta, registros):
    fieldnames = ['numero_fila', 'fecha', 'finca', 'producto', 'cantidad', 'unidad', 'zona', 'observacion']
    with open(ruta, 'w', encoding='utf-8', newline='') as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=fieldnames)
        escritor.writeheader()
        for registro in registros:
            escritor.writerow({campo: registro.get(campo, '') for campo in fieldnames})


def construir_reporte(registros_totales, registros_validos, registros_revision, totales_finca, totales_producto, totales_zona):
    total_general = sum(registro['cantidad'] for registro in registros_validos)
    finca_destacada = max(totales_finca, key=lambda finca: totales_finca[finca]['total'])
    producto_destacado = max(totales_producto, key=lambda producto: totales_producto[producto]['total'])
    zona_destacada = max(totales_zona, key=lambda zona: totales_zona[zona]['total'])

    lineas = []
    lineas.append('ENTREGA FINAL - REPORTE DE PRODUCCION RURAL')
    lineas.append('=' * 64)
    lineas.append('Estudiantes: Juan Esteban Rendon Arroyave y Jeronimo Roman')
    lineas.append('Grupo: Manana')
    lineas.append('Fecha de entrega: 09 de junio de 2026')
    lineas.append('Contexto: cierre tecnico de un proyecto de analisis rural con mejora continua.')
    lineas.append('')
    lineas.append('1. Resumen general')
    lineas.append('-' * 64)
    lineas.append(f'Registros totales leidos: {len(registros_totales)}')
    lineas.append(f'Registros validos analizados: {len(registros_validos)}')
    lineas.append(f'Registros enviados a revision: {len(registros_revision)}')
    lineas.append(f'Total general de produccion validada: {total_general}')
    lineas.append(f'Finca destacada: {finca_destacada} ({totales_finca[finca_destacada]["total"]})')
    lineas.append(f'Producto destacado: {producto_destacado} ({totales_producto[producto_destacado]["total"]})')
    lineas.append(f'Zona destacada: {zona_destacada} ({totales_zona[zona_destacada]["total"]})')
    lineas.append('')
    lineas.append('2. Totales por finca')
    lineas.append('-' * 64)
    for finca, datos in sorted(totales_finca.items(), key=lambda item: item[1]['total'], reverse=True):
        lineas.append(f'- {finca}: total {datos["total"]}, registros {datos["registros"]}, promedio {datos["promedio"]}')
    lineas.append('')
    lineas.append('3. Totales por producto')
    lineas.append('-' * 64)
    for producto, datos in sorted(totales_producto.items(), key=lambda item: item[1]['total'], reverse=True):
        lineas.append(f'- {producto}: total {datos["total"]}, registros {datos["registros"]}, promedio {datos["promedio"]}')
    lineas.append('')
    lineas.append('4. Totales por zona')
    lineas.append('-' * 64)
    for zona, datos in sorted(totales_zona.items(), key=lambda item: item[1]['total'], reverse=True):
        lineas.append(f'- {zona}: total {datos["total"]}, registros {datos["registros"]}, promedio {datos["promedio"]}')
    lineas.append('')
    lineas.append('5. Mejoras aplicadas')
    lineas.append('-' * 64)
    lineas.append('- Se corrigio BASE_DIR para apuntar a la raiz real del proyecto.')
    lineas.append('- Se corrigio DATA_FILE para leer data/produccion_final.csv.')
    lineas.append('- Se uso la columna real cantidad y se validaron datos numericos.')
    lineas.append('- Se reemplazo el filtro inexistente por una validacion real de campos obligatorios y cantidades positivas.')
    lineas.append('- Se creo automaticamente la carpeta reportes/ antes de guardar resultados.')
    lineas.append('- Se agregaron archivos CSV de resumen y registros para revision.')
    lineas.append('')
    lineas.append('6. Transferencia del aprendizaje')
    lineas.append('- La misma ruta de trabajo puede aplicarse a inventarios escolares, control de asistencia, ventas de una tienda o seguimiento de herramientas comunitarias.')
    lineas.append('- El aprendizaje central es que una entrega final debe ser funcional, documentada, verificable y entendible por otra persona.')
    lineas.append('')
    lineas.append('7. Conclusion tecnica')
    lineas.append('- La entrega final quedo organizada porque el codigo procesa datos reales del CSV, genera resultados verificables y documenta los cambios aplicados.')
    return '\n'.join(lineas)


def guardar_reporte(texto):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, 'w', encoding='utf-8') as archivo:
        archivo.write(texto)


def main():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    registros = cargar_datos(DATA_FILE)
    registros_validos, registros_revision = separar_registros(registros)

    if not registros_validos:
        raise ValueError('No hay registros validos para generar el reporte final.')

    totales_finca = calcular_totales(registros_validos, 'finca')
    totales_producto = calcular_totales(registros_validos, 'producto')
    totales_zona = calcular_totales(registros_validos, 'zona')

    guardar_resumen(RESUMEN_FINCAS_FILE, totales_finca, 'finca')
    guardar_resumen(RESUMEN_PRODUCTOS_FILE, totales_producto, 'producto')
    guardar_resumen(RESUMEN_ZONAS_FILE, totales_zona, 'zona')
    guardar_registros_revision(REVISION_FILE, registros_revision)

    reporte = construir_reporte(registros, registros_validos, registros_revision, totales_finca, totales_producto, totales_zona)
    guardar_reporte(reporte)
    print(reporte)
    print('\nReporte generado en:', REPORT_FILE)
    print('Resumen por finca:', RESUMEN_FINCAS_FILE)
    print('Resumen por producto:', RESUMEN_PRODUCTOS_FILE)
    print('Resumen por zona:', RESUMEN_ZONAS_FILE)
    print('Registros para revision:', REVISION_FILE)


if __name__ == '__main__':
    main()
