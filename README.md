# Semana 16 - Practica guiada de cierre

## Estudiantes

- Juan Esteban Rendon Arroyave
- Jeronimo Roman

**Grupo:** Manana  
**Fecha:** 09 de junio de 2026

## Tema

Entrega final, reflexion, transferencia y mejora continua a partir de retroalimentacion.

## Proposito

Este proyecto prepara una entrega final organizada, verificable y documentada. La actividad consiste en abrir el proyecto, ejecutar los scripts, diagnosticar errores, corregir el procesamiento de datos, generar evidencias, completar la bitacora, validar la entrega y explicar como el aprendizaje puede transferirse a otros contextos.

## Reto contextual

Una comunidad rural necesita cerrar el analisis de produccion realizado durante las semanas anteriores. La entrega final debe demostrar que el proyecto funciona, que los datos fueron revisados, que las mejoras fueron aplicadas y que el aprendizaje puede usarse en nuevos problemas, como inventarios, asistencia escolar, ventas o seguimiento de recursos comunitarios.

## Estructura del proyecto

```text
Semana16_Practica_Cierre_ESTUDIANTE-main/
|-- README.md
|-- requirements.txt
|-- data/
|   |-- produccion_final.csv
|-- docs/
|   |-- GUIA_PRACTICA_ESTUDIANTE.md
|   |-- descripcion_moodle.txt
|   |-- explicacion_bloque_a_bloque.md
|   |-- guia_errores_y_pistas.md
|   |-- rubrica.md
|-- entrega_final/
|   |-- reflexion_transferencia.md
|-- evidencias/
|   |-- bitacora_mejora.md
|   |-- capturas/
|-- plantillas/
|   |-- checklist_entrega_final.md
|-- reportes/
|   |-- reporte_final.txt
|   |-- resumen_por_finca.csv
|   |-- resumen_por_producto.csv
|   |-- resumen_por_zona.csv
|   |-- registros_para_revision.csv
|   |-- grafico_fincas.png
|   |-- grafico_productos.png
|   |-- grafico_zonas.png
|   |-- dashboard_entrega_final.html
|   |-- assets/dashboard.css
|-- src/
    |-- 00_verificar_entorno.py
    |-- 01_explorar_datos.py
    |-- main.py
    |-- generar_graficos.py
    |-- generar_dashboard.py
    |-- validar_entrega.py
```

## Requisitos

El laboratorio usa principalmente librerias estandar de Python. Para generar los graficos se usa `matplotlib`, disponible en el entorno de trabajo usado para esta entrega.

## Comandos de ejecucion

Ejecutar desde la raiz del proyecto:

```bash
python src/00_verificar_entorno.py
python src/01_explorar_datos.py
python src/main.py
python src/generar_graficos.py
python src/generar_dashboard.py
python src/validar_entrega.py
```

## Resultado esperado

Al finalizar, el proyecto genera:

```text
reportes/reporte_final.txt
reportes/resumen_por_finca.csv
reportes/resumen_por_producto.csv
reportes/resumen_por_zona.csv
reportes/registros_para_revision.csv
reportes/grafico_fincas.png
reportes/grafico_productos.png
reportes/grafico_zonas.png
reportes/dashboard_entrega_final.html
```

Tambien quedan completos:

```text
evidencias/bitacora_mejora.md
entrega_final/reflexion_transferencia.md
plantillas/checklist_entrega_final.md
```

## Errores corregidos

1. `BASE_DIR` apuntaba a `src/` y no a la raiz del proyecto.
2. `DATA_FILE` buscaba `data/produccion.csv`, pero el archivo correcto era `data/produccion_final.csv`.
3. El codigo usaba la columna inexistente `cantidad_producida`; se corrigio a `cantidad`.
4. El filtro usaba la columna inexistente `estado`; se reemplazo por validacion real de campos obligatorios y cantidades positivas.
5. El guardado del reporte no garantizaba la existencia de `reportes/`; se agrego creacion automatica de la carpeta.
6. La entrega se amplio con resumenes CSV, graficos, dashboard visual, evidencias y validador final.

## Evidencias

Las evidencias estan en:

```text
evidencias/capturas/
```

Incluyen estructura del proyecto, verificacion del entorno, exploracion del CSV, error inicial, reporte generado, validacion final, dashboard visual y mapa conceptual.

## Conclusion

La entrega final queda organizada, validada y documentada. El proyecto demuestra mejora continua porque parte de errores intencionales, aplica correcciones tecnicas, genera evidencias y comunica los resultados mediante archivos, graficos, dashboard y reflexion de transferencia.
