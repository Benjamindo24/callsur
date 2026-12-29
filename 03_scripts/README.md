# Scripts

En el orden en que se usan:

| Paso | Archivo |
|---|---|
| 1. Limpiar los datos | `limpiar_datos.py` |
| 2. Crear la base de datos y cargarla | `callsur.sql` y `cargar_datos.py` |
| 3. Describir la rotación | `analisis_rotacion.sql` y `curva_permanencia.py` |
| 4. Explorar los factores | `analisis_factores.sql`, `prueba_supervisores.py`, `prueba_grupos.py` y `reasignados_supervisor.py` |
| 5. Calcular las cifras de las conclusiones | `cifras_conclusiones.py` |
| 6. Preparar los datos del reporte de Power BI | `preparar_reporte.py` |

`callsur.sql` borra las tablas si ya existen y las crea vacías.
