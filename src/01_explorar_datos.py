from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / 'data' / 'produccion_final.csv'

print('Exploracion inicial de datos')
print('Archivo:', DATA_FILE)

with open(DATA_FILE, encoding='utf-8') as archivo:
    lector = csv.DictReader(archivo)
    filas = list(lector)

print('Cantidad de registros:', len(filas))
print('Columnas:', ', '.join(filas[0].keys()))
print('\nPrimeros 5 registros:')
for fila in filas[:5]:
    print(fila)
