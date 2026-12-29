# CallSur: análisis de la rotación temprana en un call center

Proyecto de people analytics sobre un centro de contacto ficticio: desde las entrevistas hasta el análisis de datos, el rediseño de la selección y la automatización de una etapa.

**[Ver la página interactiva](https://benjamindo24.github.io/callsur/)**

*La empresa, las personas y los datos son ficticios, generados con IA.*

## El caso
CallSur atiende por teléfono a clientes de 3 bancos y 2 compañías de telecomunicaciones, y contrata a unas 400 personas al año. Desde mediados de 2025, su rotación antes de los 6 meses subió de 30% a 39%.

## Qué encontré
- Más de la mitad de quienes se van lo hace antes de atender su primera llamada.
- Quienes trabajan en un puesto distinto al que fueron elegidos se van más: 58%, contra 37%.
- La rotación cambia mucho según el supervisor: es lo primero que recomiendo investigar.

## Contenido
| Carpeta | Qué contiene |
|---|---|
| [01_caso](01_caso) | La empresa, las entrevistas, el diagnóstico, el perfil del cargo y el proceso nuevo |
| [02_datos](02_datos) | Archivos originales y limpios |
| [03_scripts](03_scripts) | Base de datos, limpieza y análisis |
| [04_resultados](04_resultados) | Conclusiones, análisis y metodología |
| [05_automatizacion](05_automatizacion) | Reparto de postulaciones y correo diario a las analistas |
| [06_reporte](06_reporte) | Reporte mensual de rotación en Power BI |

## Herramientas
| Herramienta | Qué se hizo |
|---|---|
| MySQL | Base de datos de 7 tablas y 16 consultas de análisis |
| Python | Limpieza de 5 archivos (unas 25.000 filas) y pruebas estadísticas |
| Power Automate | Flujo que recibe postulaciones, corrige el RUT, las reparte y avisa si algo falla |
| Power BI | Reporte de una hoja con filtro por campaña y 4 medidas en DAX |

## Cómo usé la IA
Trabajé con IA en todas las etapas, desde crear el caso y los datos hasta el análisis. Mi trabajo fue definir las preguntas, decidir las reglas de limpieza, anotar qué esperaba antes de ver varios de los resultados, revisar los resultados y armar la automatización.
