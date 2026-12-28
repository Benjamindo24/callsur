# Rotación antes de los 6 meses: primera parte del análisis

**Fecha:** 17-12-2026 · **Datos:** 843 contratos con ingreso entre junio de 2024 y mayo de 2026 · **Consultas:** `03_scripts/analisis_rotacion.sql`

> La rotación en la primera parte (quienes no llegan el primer día) es mucho más grande de lo que yo pensaba, y la rotación en el periodo de capacitación aumentó mucho, lo cual es un tema en el que vale la pena indagar, ya que es algo sin mucha explicación.

## Conclusiones por ahora
Describen qué pasa, no por qué.

- La rotación antes de los 6 meses subió de 30% a 39% desde mediados de 2025.
- Subió tanto en banco (27% a 34%) como en telco (34% a 43%), aunque en telco es más alta.
- Más de la mitad de las salidas (155 de 295) ocurre antes de la primera llamada: 102 personas no llegaron el primer día y 53 se fueron en la capacitación.
- La subida está en la capacitación y en los primeros meses atendiendo, no en los que no llegan.

## Cifras
"Antes" y "después" se separan el 1 de junio de 2025, fecha aproximada de entrada de la segunda telco.

**Rotación por campaña**

| Campaña | Antes | Después | Todo el período |
|---|---|---|---|
| Banco | 27,4% (66 de 241) | 34,0% (67 de 197) | 30,4% (133 de 438) |
| Telco | 34,2% (50 de 146) | 43,2% (112 de 259) | 40,0% (162 de 405) |
| Total | 30,0% (116 de 387) | 39,3% (179 de 456) | 35,0% (295 de 843) |

**Momento de la salida**

| Momento | Salidas | Banco | Telco |
|---|---|---|---|
| No llegó el primer día | 102 | 50 | 52 |
| En capacitación (semanas 1 a 3) | 53 | 23 | 30 |
| Ya atendiendo (semana 4 a mes 6) | 140 | 60 | 80 |

**De cada 100 personas que entran, cuántas se van en cada momento**

| Momento | Antes | Después |
|---|---|---|
| No llegó el primer día | 12,1 | 12,1 |
| En capacitación | 4,1 | 8,1 |
| Ya atendiendo | 13,7 | 19,1 |

## Qué tener presente
- Los datos son ficticios.
- La subida total es clara. Al separar por campaña hay menos personas en cada grupo, y la de banco es menos segura.
- Se cuentan contratos: quien volvió a entrar aparece más de una vez.
- Quienes no llegaron el primer día cuentan como salidas, porque aparecen en remuneraciones.

## Curva de permanencia

De cada 100 personas que entran, cuántas siguen. Incluye a todos los que entraron desde junio de 2024 (1.058), también a los recientes: cada persona cuenta mientras se la pudo observar (método de Kaplan-Meier).

| | Entran | Día 1 | Mes 1 | Mes 2 | Mes 3 | Mes 6 | Mes 12 |
|---|---|---|---|---|---|---|---|
| Banco | 100 | 89 | 80 | 77 | 73 | 69 | 55 |
| Telco | 100 | 86 | 75 | 69 | 62 | 59 | 46 |

- La caída más grande ocurre el primer día: personas que no llegan a la capacitación.
- Entre el mes 3 y el 6 la curva casi se aplana.
- Expectativa previa al mes 3: banco 80 y telco 75. La caída fue más rápida (73 y 62).
- Después del mes 6 hay otra caída: cerca de 20 de cada 100 que llegan ahí se van antes del año. No aumentó de forma clara con la segunda telco (20 antes, 22 después) y es parecida en banco y telco. Por eso el análisis se concentra en los primeros 6 meses, donde sí subió la rotación. El 22 es menos preciso, porque varias de esas personas todavía no cumplen un año.
