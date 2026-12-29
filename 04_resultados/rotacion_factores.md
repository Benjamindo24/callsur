# Rotación antes de los 6 meses: factores

**Datos:** 843 contratos con ingreso entre junio de 2024 y mayo de 2026. La sección 1 usa solo los 456 que entraron desde junio de 2025 · **Consultas:** `03_scripts/analisis_factores.sql`

## 1. Reasignación de banco a telco (18-12-2026)
Desde mediados de 2025, Daniela selecciona para banco y Javiera para telco. El 27% de las personas elegidas para banco terminó trabajando en telco.

| Seleccionó | Elegida para | Trabaja en | Entraron | Se fue antes de 6 meses | No llegó | Capacitación | Atendiendo |
|---|---|---|---|---|---|---|---|
| Daniela | banco | banco | 197 | 34,0% | 12,7% | 6,6% | 14,7% |
| Daniela | banco | telco | 74 | 58,1% | 13,5% | 14,9% | 29,7% |
| Javiera | telco | telco | 185 | 37,3% | 10,8% | 7,0% | 19,5% |

**Lo que muestra:**
- Entre las elegidas para banco, las que terminan en telco se van mucho más (58% contra 34%). La analista y la campaña elegida son las mismas, así que la diferencia apunta al cambio de destino.
- Dentro de telco, las elegidas para banco se van más que las elegidas para telco (58% contra 37%).
- La mayor diferencia está en la capacitación (el doble) y en los primeros meses atendiendo; en quienes no llegan, casi no hay diferencia.
- Ninguna de las dos diferencias se explica por azar (prueba chi-cuadrado, p < 0,01).

**Qué tener presente:** la reasignación explica una parte de la subida, no toda: en banco la rotación también subió y ahí no hay reasignación. Las 74 personas reasignadas son un grupo chico.

## 2. Supervisor (18-12-2026)
El supervisor se conoce desde la semana 4, con la primera nota de calidad semanal. Solo dice algo de quienes se van ya atendiendo. Se compara dentro de una misma campaña, porque telco tiene más rotación que banco.

**Telco, 23 supervisores, 317 personas (ingresos junio 2024 a mayo 2026).** Se fue el 23,3%, pero varía mucho entre supervisores: entre los que recibieron 20 personas o más, va de 10% (3 de 30) a 55% (11 de 20).
- Las diferencias entre supervisores son más grandes de lo que daría el azar (prueba chi-cuadrado, p = 0,0008; confirmada con 20.000 simulaciones en `03_scripts/prueba_supervisores.py`).
- En banco la diferencia es menos clara, por eso la conclusión es solo para telco.

**Supervisores nuevos y antiguos (ingresos desde junio 2025).** Banco no tiene supervisores nuevos; telco sumó 11 desde junio 2025, con la segunda telco.

| Campaña | Supervisores | Llegaron | Se fueron |
|---|---|---|---|
| Banco, antiguos | 21 | 159 | 18,2% |
| Telco, antiguos | 12 | 119 | 23,5% |
| Telco, nuevos | 11 | 82 | 31,7% |

- Los nuevos pierden más, pero la diferencia puede ser azar (p = 0,26).

**Lo que muestra:** el supervisor que le toca a la persona influye, pero estos datos no dicen qué hace distinto el que pierde más gente. Coincide con lo que dijo la jefa de operaciones: hay supervisores que acompañan y otros que solo corrigen.

**Qué tener presente:** muchos supervisores reciben pocas personas, así que el lugar de cada uno en la lista es poco preciso. No sirve para evaluar a un supervisor en particular.

## 3. Llamadas y faltas (18-12-2026)
Datos del reporte mensual del bono, que parte en el tercer mes. Se mira el primer mes de cada persona en el reporte. Solo incluye 42 de las 295 salidas (las que ocurren entre el tercer y el sexto mes).

| Campaña | Resultado | Personas | Llamadas por día | Con al menos una falta sin aviso |
|---|---|---|---|---|
| Banco | Se fue antes de 6 meses | 20 | 54,6 | 50,0% |
| Banco | Se quedó | 305 | 55,8 | 17,7% |
| Telco | Se fue antes de 6 meses | 22 | 75,8 | 40,9% |
| Telco | Se quedó | 243 | 75,4 | 18,9% |

**Lo que muestra:**
- Llamadas: dentro de cada campaña, quienes se van y quienes se quedan atienden casi lo mismo. El sistema reparte las llamadas, así que la carga cambia entre campañas, no entre personas.
- Faltas: quienes se van faltan sin aviso más del doble que quienes se quedan (prueba exacta de Fisher: banco p = 0,002; telco p = 0,02). Las faltas justificadas son parecidas.

**Qué tener presente:** las faltas sin aviso son una señal de aviso, no una causa: muestran a quien ya se está yendo. Podrían servir para detectar a tiempo a quien está en riesgo.

## 4. Referidos (18-12-2026)
Ingresos de junio 2024 a mayo 2026. En los Excel de selección, la marca de referido se anotaba solo a veces: "no se sabe" mezcla a quienes llegaron por otras vías con referidos sin marcar.

| Campaña | Referido | Entraron | Se fue antes de 6 meses |
|---|---|---|---|
| Banco | Sí | 42 | 23,8% |
| Banco | No se sabe | 321 | 30,8% |
| Telco | Sí | 51 | 31,4% |
| Telco | No se sabe | 306 | 42,5% |

**Lo que muestra:** en las dos campañas, los marcados como referidos se fueron menos, como cree la analista de banco. Pero son pocos y la diferencia puede ser azar (prueba exacta de Fisher: banco p = 0,47; telco p = 0,17). No se puede afirmar que los referidos duren más.

**Qué tener presente:** a 123 de los 843 contratos no se les encontró su selección, todos de antes de junio 2025. 121 no aparecen en ningún Excel: el de la analista de telco empieza en diciembre de 2024, cuando ella entró a CallSur, y de quien seleccionaba antes no hay registros (supuesto). Las personas sin selección se fueron en una proporción parecida al resto (banco 32% contra 25%; telco 33% contra 35%); la diferencia puede deberse al azar, así que su ausencia no debería torcer los resultados.

## 5. Grupos de capacitación (18-12-2026)
Los datos no registran quién capacitó a cada grupo, pero sí a qué grupo de capacitación entró cada persona. Se revisó si las salidas durante la capacitación se concentran en algunos grupos. 58 grupos, 582 personas que llegaron el primer día, 37 salidas en capacitación (faltan las personas sin selección de 2024).

- **Telco:** las salidas se reparten parejo entre los grupos (simulación, p = 0,88).
- **Banco:** las salidas se concentran en pocos grupos (simulación, p = 0,04). Tres grupos reúnen 10 de las 18 salidas: G-91B (4 de 13), G-63B (3 de 14) y G-89B (3 de 10).

**Lo que podría mostrar:** en banco, algunos grupos salen peor preparados que otros, como dijo la jefa de operaciones. Esto ayudaría a entender por qué las salidas en capacitación también subieron en banco, donde no hay reasignación.

**Limitaciones:** es una pista, no una conclusión. El resultado de banco está en el límite y viene después de varias pruebas, así que podría deberse al azar. Además, sin saber quién capacitó a cada grupo, la diferencia no se puede atribuir a la capacitadora: también podría deberse a la fecha o a las personas de cada grupo.

**Recomendación:** registrar la capacitadora de cada grupo, como ya considera el diseño del proceso nuevo.

## 6. Costo de las salidas antes de los 6 meses (18-12-2026)
Estimación con 295 salidas (ingresos de junio 2024 a mayo 2026) y supuestos: sueldo del ejecutivo $580.000 (caso); analista de selección $1.200.000 y capacitadora $1.000.000 (supuestos). Selección: ~7 horas de analista por contratación ($47.000). Capacitadora: 3 semanas repartidas entre ~15 personas ($50.000).

| Momento | Salidas | Costo directo por persona | Costo total por persona |
|---|---|---|---|
| No llegó | 102 | $0 | $47.000 |
| En capacitación (12,5 días en promedio) | 53 | $242.000 | $339.000 |
| Ya atendiendo | 140 | $406.000 | $503.000 |

- **Costo directo** (sueldo pagado sin que la persona alcance a producir): unos $35 millones al año.
- **Costo total** (más el tiempo de analistas y capacitadoras, que son sueldos fijos pero se usan en reemplazar a quien se va): unos $47 millones al año, cerca de $316.000 por salida.

**Lo que muestra:** comparado con los sueldos de los ejecutivos (más de $4.000 millones al año), es poco. La cifra sirve para comparar con lo que costaría reducir la rotación (por ejemplo, tutores), no por sí sola.

**Qué tener presente:** es conservadora. No incluye cotizaciones del empleador, el menor rendimiento del primer mes ni las horas extra o llamadas sin atender mientras falta gente.
