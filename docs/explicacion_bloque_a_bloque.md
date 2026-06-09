# Explicacion bloque a bloque del proyecto

## Bloque de rutas
Define donde esta la raiz del proyecto, donde esta el CSV y donde se guardara el reporte final. Este bloque es clave porque muchos errores aparecen cuando el codigo busca archivos en una carpeta incorrecta.

## Bloque de carga de datos
Abre el archivo CSV y convierte cada fila en un diccionario. Aqui debes revisar los nombres reales de las columnas.

## Bloque de filtrado
Permite decidir que registros se consideran validos. Si el CSV no tiene una columna especifica, el filtro debe adaptarse a las columnas reales.

## Bloque de calculo
Suma cantidades por finca o por producto. Este bloque permite transformar datos en informacion util.

## Bloque de construccion del reporte
Organiza los resultados en texto claro. Una entrega final debe ser entendible por otra persona.

## Bloque de guardado
Crea o usa la carpeta `reportes/` y guarda el archivo final. Aqui se evidencia que el programa produce una salida verificable.

## Bloque main
Coordina todo el proceso: cargar datos, filtrar, calcular, construir reporte, guardar y mostrar resultados.
