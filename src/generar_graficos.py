from pathlib import Path
import csv
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / 'reportes'


def leer_resumen(nombre):
    ruta = REPORTS_DIR / nombre
    with open(ruta, encoding='utf-8', newline='') as archivo:
        return [dict(row) for row in csv.DictReader(archivo)]


def grafico_barras(filas, campo, titulo, salida, top=None):
    filas = sorted(filas, key=lambda row: int(float(row['total'])), reverse=True)
    if top:
        filas = filas[:top]
    labels = [row[campo] for row in filas]
    valores = [int(float(row['total'])) for row in filas]

    fig, ax = plt.subplots(figsize=(11, 6.5))
    ax.bar(labels, valores)
    ax.set_title(titulo, fontsize=18, pad=18)
    ax.set_xlabel(campo.capitalize(), fontsize=12)
    ax.set_ylabel('Total validado', fontsize=12)
    ax.tick_params(axis='x', rotation=25)
    ax.grid(axis='y', alpha=0.25)
    for i, valor in enumerate(valores):
        ax.text(i, valor, f'{valor}', ha='center', va='bottom', fontsize=10)
    fig.tight_layout()
    fig.savefig(REPORTS_DIR / salida, dpi=180)
    plt.close(fig)


def main():
    REPORTS_DIR.mkdir(exist_ok=True)
    grafico_barras(leer_resumen('resumen_por_finca.csv'), 'finca', 'Produccion validada por finca', 'grafico_fincas.png')
    grafico_barras(leer_resumen('resumen_por_producto.csv'), 'producto', 'Produccion validada por producto', 'grafico_productos.png')
    grafico_barras(leer_resumen('resumen_por_zona.csv'), 'zona', 'Produccion validada por zona', 'grafico_zonas.png')
    print('Graficos generados correctamente en la carpeta reportes/.')


if __name__ == '__main__':
    main()
