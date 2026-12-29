# Metodología

## Los datos
Son ficticios y los generó una IA. No conozco las reglas con que se crearon. Cubren de junio de 2024 a noviembre de 2026.

## Limpieza
Los archivos originales no se modificaron: los corregidos se guardan aparte.

| Problema | Filas | Qué se hizo | Por qué |
|---|---|---|---|
| Formatos distintos de RUT, fecha, teléfono y campaña | Todas | Se escriben igual en todos los archivos | Un RUT escrito de dos formas parece dos personas |
| Filas repetidas | 87 | Queda una | Contarlas dos veces altera los resultados |
| RUT mal escrito | 39 | Se corrige si hay una sola persona posible y otro dato lo confirma | Sin confirmarlo, se atribuirían datos a otra persona |
| Notas de calidad vacías | 24 | Quedan vacías | Rellenarlas sería inventar un dato |
| Selección sin RUT | 18 | Se apartan | No se pueden unir con el resto |
| "Abandono" como tipo de salida | 14 | Se mantiene aparte de "renuncia" | Dejar de ir no es lo mismo que renunciar |
| Salida anterior al ingreso | 5 | Se estima con la última vez que la persona aparece en los datos | Dejarla vacía diría que sigue trabajando |
| Notas sobre 100 | 3 | Se dividen por 10 | Les faltaba la coma |

## Cómo se cuenta la rotación
- Es el porcentaje de contratos que terminó antes de los 6 meses.
- Incluye a quienes entraron entre junio de 2024 y mayo de 2026 (843 contratos). Los que entraron después todavía no cumplen 6 meses. Los que entraron antes quedan fuera, porque los datos no muestran a quienes ya se habían ido.
- Las salidas se separan en tres momentos: no llegó, en capacitación y ya atendiendo.
- Quienes no llegaron el primer día cuentan como salidas. Supuse que ya habían firmado contrato, porque aparecen en los datos de remuneraciones. Sin ellos, la rotación sube igual (de 20% a 31%), pero ya no es cierto que más de la mitad se vaya antes de la primera llamada (27%).
- La curva de permanencia usa a todos los que entraron desde junio de 2024 (1.058), también a los recientes.

## Lo que esperaba y lo que salió
Antes de ver estos cuatro resultados, anoté qué esperaba.

| Esperaba | Resultado | |
|---|---|---|
| Más rotación en telco que en banco (45% y 35%) | 40% y 30% | Acerté la dirección |
| Los elegidos para banco que trabajan en telco se van más | 58%, contra 37% | Acerté |
| La mayoría se va cuando ya está atendiendo | Más de la mitad se va antes | Me equivoqué |
| Quienes atienden más llamadas se van más | Atienden casi lo mismo | Me equivoqué |

## Pruebas estadísticas
Con grupos chicos, una diferencia puede deberse al azar. Lo comprobé con chi-cuadrado, la prueba exacta de Fisher y simulaciones.
