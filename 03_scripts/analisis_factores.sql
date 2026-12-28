-- Factores de la rotación antes de los 6 meses (18-12-2026)
-- Resultados en 04_resultados/rotacion_factores.md

USE callsur;

-- 1. Reasignación: para qué campaña se eligió a la persona y dónde terminó trabajando
-- Período: ingresos entre junio de 2025 y mayo de 2026 (desde que cada analista selecciona para un solo rubro).
-- Une el contrato con la selección por RUT; el llamado debe ser de los 60 días anteriores al ingreso.
-- Porcentajes:
--   pct_de_sus_elegidos: de las personas que eligió la analista, qué parte terminó en esa campaña
--   pct_se_fue_6_meses: de las que entraron en esa fila, cuántas se fueron antes de los 6 meses
--   pct_no_llego, pct_capacitacion, pct_atendiendo: lo mismo, separado por momento de la salida
--   (las tres suman pct_se_fue_6_meses)
SELECT
  s.analista AS analista,
  s.campana AS campana_elegida,
  r.campana AS campana_donde_trabaja,
  COUNT(*) AS entraron,
  ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY s.analista), 1) AS pct_de_sus_elegidos,
  ROUND(100 * SUM(r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS pct_se_fue_6_meses,
  ROUND(100 * SUM(r.fecha_salida = r.fecha_ingreso) / COUNT(*), 1) AS pct_no_llego,
  ROUND(100 * SUM(r.fecha_salida > r.fecha_ingreso AND r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 3 WEEK)) / COUNT(*), 1) AS pct_capacitacion,
  ROUND(100 * SUM(r.fecha_salida >= DATE_ADD(r.fecha_ingreso, INTERVAL 3 WEEK) AND r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS pct_atendiendo
FROM remuneraciones r
JOIN seleccion_anterior s
  ON s.rut = r.rut
  AND s.estado IN ('queda', 'contratado', 'ok contrato')
  AND s.fecha_llamado BETWEEN DATE_SUB(r.fecha_ingreso, INTERVAL 60 DAY) AND r.fecha_ingreso
WHERE r.fecha_ingreso BETWEEN '2025-06-01' AND '2026-05-31'
GROUP BY s.analista, s.campana, r.campana
ORDER BY s.analista, r.campana;

-- 2. Supervisor: rotación por supervisor, solo telco
-- El supervisor de cada persona sale de su primera nota de calidad semanal (desde la semana 4).
-- Solo incluye a quienes llegaron a un equipo (no a quienes no llegaron ni a quienes se fueron en capacitación).
-- El resultado se exportó a 02_datos/procesados/supervisores_telco.csv para la prueba de 03_scripts/prueba_supervisores.py
WITH primera_nota AS (
  SELECT
    r.id_contrato,
    r.campana,
    r.fecha_ingreso,
    r.fecha_salida,
    n.supervisor,
    ROW_NUMBER() OVER (PARTITION BY r.id_contrato ORDER BY n.fecha_evaluacion) AS orden
  FROM remuneraciones r
  JOIN notas_semanales n
    ON n.rut = r.rut
    AND n.fecha_evaluacion BETWEEN r.fecha_ingreso AND COALESCE(r.fecha_salida, CURDATE())
  WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
)
SELECT
  supervisor,
  COUNT(*) AS llegaron,
  SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS pct_se_fue_6_meses,
  MIN(fecha_ingreso) AS primer_ingreso,
  MAX(fecha_ingreso) AS ultimo_ingreso
FROM primera_nota
WHERE orden = 1
  AND campana = 'telco'
GROUP BY supervisor
ORDER BY pct_se_fue_6_meses DESC;

-- 3. Supervisores nuevos y antiguos (ingresos desde junio de 2025)
-- Antiguo: recibió gente antes de junio de 2025. Nuevo: recibió gente recién desde junio de 2025.
WITH primera_nota AS (
  SELECT
    r.id_contrato,
    r.campana,
    r.fecha_ingreso,
    r.fecha_salida,
    n.supervisor,
    ROW_NUMBER() OVER (PARTITION BY r.id_contrato ORDER BY n.fecha_evaluacion) AS orden
  FROM remuneraciones r
  JOIN notas_semanales n
    ON n.rut = r.rut
    AND n.fecha_evaluacion BETWEEN r.fecha_ingreso AND COALESCE(r.fecha_salida, CURDATE())
  WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
),
con_tipo AS (
  SELECT
    *,
    IF(MIN(fecha_ingreso) OVER (PARTITION BY supervisor) < '2025-06-01', 'antiguo', 'nuevo') AS tipo_supervisor
  FROM primera_nota
  WHERE orden = 1
)
SELECT
  campana,
  tipo_supervisor,
  COUNT(DISTINCT supervisor) AS supervisores,
  COUNT(*) AS llegaron,
  SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS pct_se_fue_6_meses
FROM con_tipo
WHERE fecha_ingreso >= '2025-06-01'
GROUP BY campana, tipo_supervisor
ORDER BY campana, tipo_supervisor;

-- 4. Llamadas por día: primer mes de cada persona en el reporte mensual del bono
-- El reporte parte en el tercer mes: solo incluye las salidas entre el tercer y el sexto mes (42 de 295).
WITH primer_reporte AS (
  SELECT
    r.id_contrato,
    r.campana,
    r.fecha_ingreso,
    r.fecha_salida,
    m.llamadas_por_dia,
    ROW_NUMBER() OVER (PARTITION BY r.id_contrato ORDER BY m.mes) AS orden
  FROM remuneraciones r
  JOIN reporte_mensual m
    ON m.rut = r.rut
    AND m.mes BETWEEN r.fecha_ingreso AND COALESCE(r.fecha_salida, CURDATE())
  WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
)
SELECT
  campana,
  IF(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH), 'se fue antes de 6 meses', 'se quedó') AS resultado,
  COUNT(*) AS personas,
  ROUND(AVG(llamadas_por_dia), 1) AS llamadas_por_dia_promedio
FROM primer_reporte
WHERE orden = 1
GROUP BY campana, resultado
ORDER BY campana, resultado;

-- 5. Faltas: mismo mes y mismas personas que la consulta 4
-- pct_con_falta_injustificada: de las personas de la fila, cuántas faltaron sin aviso al menos un día ese mes
WITH primer_reporte AS (
  SELECT
    r.id_contrato,
    r.campana,
    r.fecha_ingreso,
    r.fecha_salida,
    m.dias_faltados_justificados,
    m.dias_faltados_injustificados,
    ROW_NUMBER() OVER (PARTITION BY r.id_contrato ORDER BY m.mes) AS orden
  FROM remuneraciones r
  JOIN reporte_mensual m
    ON m.rut = r.rut
    AND m.mes BETWEEN r.fecha_ingreso AND COALESCE(r.fecha_salida, CURDATE())
  WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
)
SELECT
  campana,
  IF(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH), 'se fue antes de 6 meses', 'se quedó') AS resultado,
  COUNT(*) AS personas,
  ROUND(AVG(dias_faltados_justificados), 1) AS justificadas_promedio,
  ROUND(AVG(dias_faltados_injustificados), 1) AS injustificadas_promedio,
  ROUND(100 * SUM(dias_faltados_injustificados >= 1) / COUNT(*), 1) AS pct_con_falta_injustificada
FROM primer_reporte
WHERE orden = 1
GROUP BY campana, resultado
ORDER BY campana, resultado;

-- 6. Referidos: rotación según la marca de referido en los Excel de selección (ingresos junio 2024 a mayo 2026)
-- La marca se anotaba solo a veces: 'no_se_sabe' mezcla a quienes llegaron por otras vías con referidos sin marcar.
SELECT
  r.campana,
  s.referido,
  COUNT(*) AS entraron,
  SUM(r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS pct_se_fue_6_meses,
  ROUND(100 * SUM(r.fecha_salida = r.fecha_ingreso) / COUNT(*), 1) AS pct_no_llego
FROM remuneraciones r
JOIN seleccion_anterior s
  ON s.rut = r.rut
  AND s.estado IN ('queda', 'contratado', 'ok contrato')
  AND s.fecha_llamado BETWEEN DATE_SUB(r.fecha_ingreso, INTERVAL 60 DAY) AND r.fecha_ingreso
WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY r.campana, s.referido
ORDER BY r.campana, s.referido;

-- 7. Control: contratos sin selección, por etapa y campaña (LEFT JOIN conserva los contratos sin selección)
-- Resultado: 123 sin selección, todos antes de junio 2025 (banco 75, telco 48).
SELECT
  IF(r.fecha_ingreso < '2025-06-01', '1) antes', '2) después') AS etapa,
  r.campana,
  COUNT(*) AS contratos,
  SUM(s.id_seleccion IS NULL) AS sin_seleccion,
  SUM(s.id_seleccion IS NULL AND r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 6 MONTH)) AS sin_seleccion_y_se_fueron
FROM remuneraciones r
LEFT JOIN seleccion_anterior s
  ON s.rut = r.rut
  AND s.estado IN ('queda', 'contratado', 'ok contrato')
  AND s.fecha_llamado BETWEEN DATE_SUB(r.fecha_ingreso, INTERVAL 60 DAY) AND r.fecha_ingreso
WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY etapa, r.campana
ORDER BY etapa, r.campana;

-- 8. Control: por qué falta la selección de esos contratos
-- Resultado: 121 no están en ningún Excel; 2 están como contratados, pero las fechas no calzan.
SELECT
  CASE
    WHEN NOT EXISTS (SELECT 1 FROM seleccion_anterior s WHERE s.rut = r.rut)
      THEN '1) su RUT no está en los Excel'
    WHEN NOT EXISTS (SELECT 1 FROM seleccion_anterior s WHERE s.rut = r.rut
                     AND s.estado IN ('queda', 'contratado', 'ok contrato'))
      THEN '2) está, pero con otro estado'
    ELSE '3) está como contratado, pero las fechas no calzan'
  END AS por_que_falta,
  COUNT(*) AS personas
FROM remuneraciones r
WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
  AND NOT EXISTS (
    SELECT 1 FROM seleccion_anterior s
    WHERE s.rut = r.rut
      AND s.estado IN ('queda', 'contratado', 'ok contrato')
      AND s.fecha_llamado BETWEEN DATE_SUB(r.fecha_ingreso, INTERVAL 60 DAY) AND r.fecha_ingreso
  )
GROUP BY por_que_falta
ORDER BY por_que_falta;

-- 9. Control: llamados anotados por cada analista en cada trimestre
-- Resultado: el Excel de Javiera empieza el 3 de diciembre de 2024 (en el trimestre T4 solo hay llamados de diciembre).
SELECT
  CONCAT(YEAR(fecha_llamado), '-T', QUARTER(fecha_llamado)) AS trimestre,
  SUM(analista = 'Daniela Soto') AS llamados_daniela,
  SUM(analista = 'Javiera Fuentes') AS llamados_javiera,
  MIN(fecha_llamado) AS primer_llamado,
  MAX(fecha_llamado) AS ultimo_llamado
FROM seleccion_anterior
GROUP BY trimestre
ORDER BY trimestre;

-- 10. Grupos de capacitación: salidas durante la capacitación por grupo (ingresos junio 2024 a mayo 2026)
-- Solo cuenta a quienes llegaron el primer día. Los datos no traen la capacitadora de cada grupo.
-- El resultado se exportó a 02_datos/procesados/grupos_capacitacion.csv para la prueba de 03_scripts/prueba_grupos.py
SELECT
  s.grupo,
  r.campana,
  MIN(r.fecha_ingreso) AS inicio_grupo,
  COUNT(*) AS llegaron,
  SUM(r.fecha_salida > r.fecha_ingreso AND r.fecha_salida < DATE_ADD(r.fecha_ingreso, INTERVAL 3 WEEK)) AS se_fueron_en_capacitacion
FROM remuneraciones r
JOIN seleccion_anterior s
  ON s.rut = r.rut
  AND s.estado IN ('queda', 'contratado', 'ok contrato')
  AND s.fecha_llamado BETWEEN DATE_SUB(r.fecha_ingreso, INTERVAL 60 DAY) AND r.fecha_ingreso
WHERE r.fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
  AND s.grupo IS NOT NULL
  AND (r.fecha_salida IS NULL OR r.fecha_salida > r.fecha_ingreso)
GROUP BY s.grupo, r.campana
ORDER BY inicio_grupo;

-- 11. Costo: salidas antes de los 6 meses por momento y días promedio en la empresa
-- Los montos se calculan con supuestos en 04_resultados/rotacion_factores.md (sección 6).
SELECT
  CASE
    WHEN fecha_salida = fecha_ingreso THEN '1) no llegó'
    WHEN fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 3 WEEK) THEN '2) en capacitación'
    ELSE '3) ya atendiendo'
  END AS momento,
  COUNT(*) AS salidas,
  ROUND(AVG(DATEDIFF(fecha_salida, fecha_ingreso)), 1) AS dias_promedio_en_la_empresa
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
  AND fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)
GROUP BY momento
ORDER BY momento;
