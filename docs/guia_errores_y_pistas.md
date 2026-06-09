# Guia de errores y pistas

No mires esta guia como una solucion directa. Usala para orientar tu diagnostico.

## Error posible 1: archivo no encontrado

Pista: revisa si `BASE_DIR` apunta a la raiz del proyecto y si el nombre del archivo CSV coincide con el que esta en `data/`.

## Error posible 2: columna inexistente

Pista: ejecuta `python src/01_explorar_datos.py` y observa los nombres reales de las columnas.

## Error posible 3: filtro con columna que no existe

Pista: si el codigo usa una columna llamada `estado`, verifica si esa columna aparece en el CSV. Si no existe, define otro criterio de validacion.

## Error posible 4: carpeta de salida inexistente

Pista: antes de guardar un archivo en `reportes/`, asegúrate de que la carpeta exista.

## Error posible 5: entrega incompleta

Pista: ejecuta `python src/validar_entrega.py` y revisa que archivos faltan o parecen incompletos.
