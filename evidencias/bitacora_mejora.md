# Bitacora de mejora continua

## Datos generales

**Nombre del estudiante:** Juan Esteban Rendon Arroyave y Jeronimo Roman  
**Grupo:** Manana  
**Fecha:** 09 de junio de 2026  
**Entorno utilizado:** Visual Studio Code, terminal integrada y Python 3.

## Registro de acciones, errores y ajustes

| No. | Accion realizada | Resultado obtenido | Error o mejora detectada | Ajuste aplicado | Evidencia |
|---:|---|---|---|---|---|
| 1 | Abrimos el proyecto en el entorno de trabajo. | Se identificaron carpetas `data`, `src`, `docs`, `evidencias`, `plantillas`, `reportes` y `entrega_final`. | El proyecto estaba estructurado, pero faltaba completar la entrega final. | Se reviso la estructura completa antes de modificar archivos. | `evidencias/capturas/captura_01_estructura_proyecto.png` |
| 2 | Ejecutamos `python src/00_verificar_entorno.py`. | Python respondio correctamente y mostro la ruta de trabajo. | No se detecto error en el entorno base. | Se registro como evidencia inicial. | `evidencias/capturas/captura_02_verificacion_entorno.png` |
| 3 | Ejecutamos `python src/01_explorar_datos.py`. | El CSV mostro 420 registros y columnas reales: fecha, finca, producto, cantidad, unidad, zona y observacion. | Se confirmo que el codigo debia usar la columna `cantidad`, no `cantidad_producida`. | Se tomo la exploracion como base para corregir `main.py`. | `evidencias/capturas/captura_03_exploracion_csv.png` |
| 4 | Ejecutamos `python src/main.py` en la version inicial. | El script fallo con `FileNotFoundError`. | La ruta apuntaba a `src/data/produccion.csv`, archivo inexistente. | Se corrigio `BASE_DIR` para apuntar a la raiz y `DATA_FILE` para leer `data/produccion_final.csv`. | `evidencias/capturas/captura_04_error_inicial.png` |
| 5 | Revisamos la carga de datos del CSV. | Se detecto el uso de una columna inexistente. | El codigo intentaba convertir `cantidad_producida`. | Se reemplazo por `cantidad` y se agrego validacion numerica. | `src/main.py` corregido |
| 6 | Revisamos el filtro de registros. | Se detecto un filtro sobre `estado`, columna que no existe en el CSV. | Ese filtro impedia validar los datos reales. | Se creo una funcion de validacion que revisa campos obligatorios y cantidades positivas. | `reportes/registros_para_revision.csv` |
| 7 | Ejecutamos nuevamente `python src/main.py`. | El reporte final y los resumenes CSV se generaron correctamente. | Hacia falta ampliar resultados para evidenciar la entrega. | Se agregaron resumenes por finca, producto, zona y registros para revision. | `evidencias/capturas/captura_05_reporte_generado.png` |
| 8 | Generamos recursos visuales. | Se crearon graficos y dashboard HTML profesional. | La entrega necesitaba una comunicacion visual mas clara. | Se agrego `src/generar_dashboard.py`, `src/generar_graficos.py`, `dashboard.css` y graficos PNG. | `evidencias/capturas/captura_07_dashboard_visual.png` |
| 9 | Ejecutamos `python src/validar_entrega.py`. | El validador aprobo los elementos minimos y ampliados. | Se fortalecio la validacion de archivos y contenido. | Se actualizo el validador para revisar reporte, CSV, dashboard, CSS, graficos, bitacora y reflexion. | `evidencias/capturas/captura_06_validacion_final.png` |
| 10 | Completamos documentos finales. | README, checklist y reflexion quedaron completos. | La entrega inicial tenia plantillas sin responder. | Se redactaron las respuestas en primera persona plural, con trazabilidad y aprendizaje transferible. | `README.md`, `plantillas/checklist_entrega_final.md`, `entrega_final/reflexion_transferencia.md` |

## Mejoras aplicadas

1. Correccion tecnica de rutas y archivo de entrada para que el programa lea `data/produccion_final.csv` desde la raiz real del proyecto.
2. Correccion de columnas y validacion de datos para usar `cantidad`, separar registros validos y registrar datos que requieren revision.
3. Generacion de salidas verificables: reporte final, CSV por finca, producto y zona, registros para revision, graficos y dashboard visual.
4. Mejora documental: README completo, checklist diligenciado, reflexion de transferencia y evidencias organizadas.
5. Ampliacion del validador para comprobar que la entrega final no sea solo funcional, sino completa y verificable.

## Aprendizaje principal

Aprendimos que una entrega final de programacion no se limita a ejecutar un archivo. Tambien debe permitir que otra persona comprenda el problema, revise los comandos, observe evidencias, valide resultados y entienda las mejoras aplicadas. La mejora continua fue clave porque el proyecto inicio con errores controlados, pero cada error permitio fortalecer la entrega: primero se corrigieron rutas, despues nombres de columnas, luego validaciones, guardado de archivos, reportes, visualizacion y documentacion. Este proceso se puede transferir a otros proyectos donde sea necesario trabajar con datos, como asistencia escolar, ventas, inventarios o reportes comunitarios.
