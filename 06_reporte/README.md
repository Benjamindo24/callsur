# Reporte mensual de rotación

Hoja de Power BI para que la gerente de personas responda dos preguntas en un minuto: ¿se va más o menos gente?, ¿en qué momento se van?

![Reporte mensual de rotación en Power BI](imagenes/reporte.png)

- **Se filtra por campaña.** Al elegir banco o telco, todo se recalcula.
- **Solo cuenta a quienes ya cumplieron el plazo.** Si no, los meses más recientes siempre parecen mejores, porque esas personas todavía no han tenido tiempo de irse.
- **Tiene una alerta temprana.** La rotación a 6 meses llega tarde; las salidas en el primer mes avisan mucho antes.

Los datos salen de [preparar_reporte.py](../03_scripts/preparar_reporte.py), y los totales calzan con el análisis en SQL.
