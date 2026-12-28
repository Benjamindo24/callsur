-- Rotación antes de los 6 meses: consultas de la descripción (17-12-2026)
-- Cuentan los contratos con ingreso entre junio de 2024 y mayo de 2026 (843).
-- "Antes" y "después" se separan el 1 de junio de 2025, fecha aproximada de entrada de la segunda telco.
-- Los resultados están en 04_resultados/rotacion_descripcion.md

USE callsur;

-- 1. Rotación por campaña
SELECT
  campana,
  COUNT(*) AS entraron,
  SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS porcentaje
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY campana;

-- 2. Rotación por período de ingreso
SELECT
  CASE
    WHEN fecha_ingreso < '2024-12-01' THEN '1) jun-nov 2024'
    WHEN fecha_ingreso < '2025-06-01' THEN '2) dic 2024-may 2025'
    WHEN fecha_ingreso < '2025-12-01' THEN '3) jun-nov 2025'
    ELSE '4) dic 2025-may 2026'
  END AS periodo,
  COUNT(*) AS entraron,
  SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS porcentaje
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY periodo
ORDER BY periodo;

-- 3. Rotación por campaña, antes y después
SELECT
  campana,
  IF(fecha_ingreso < '2025-06-01', '1) antes', '2) después') AS etapa,
  COUNT(*) AS entraron,
  SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) AS se_fueron,
  ROUND(100 * SUM(fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS porcentaje
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY campana, etapa
ORDER BY campana, etapa;

-- 4. En qué momento se van (solo quienes se fueron antes de los 6 meses)
SELECT
  CASE
    WHEN fecha_salida = fecha_ingreso THEN '1) no llegó'
    WHEN fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 3 WEEK) THEN '2) en capacitación'
    ELSE '3) ya atendiendo'
  END AS momento,
  COUNT(*) AS se_fueron,
  SUM(campana = 'banco') AS banco,
  SUM(campana = 'telco') AS telco
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
  AND fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)
GROUP BY momento
ORDER BY momento;

-- 5. En qué momento subió: de cada 100 que entraron, cuántos se fueron en cada momento
SELECT
  IF(fecha_ingreso < '2025-06-01', '1) antes', '2) después') AS etapa,
  COUNT(*) AS entraron,
  ROUND(100 * SUM(fecha_salida = fecha_ingreso) / COUNT(*), 1) AS no_llego,
  ROUND(100 * SUM(fecha_salida > fecha_ingreso AND fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 3 WEEK)) / COUNT(*), 1) AS capacitacion,
  ROUND(100 * SUM(fecha_salida >= DATE_ADD(fecha_ingreso, INTERVAL 3 WEEK) AND fecha_salida < DATE_ADD(fecha_ingreso, INTERVAL 6 MONTH)) / COUNT(*), 1) AS atendiendo
FROM remuneraciones
WHERE fecha_ingreso BETWEEN '2024-06-01' AND '2026-05-31'
GROUP BY etapa
ORDER BY etapa;
