# Cálculo de las cifras de 04_resultados/conclusiones.md que no salen directamente de las consultas SQL.
# Uso, desde la carpeta del proyecto:  python 03_scripts/cifras_conclusiones.py
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / '02_datos' / 'procesados'
FIN_DATOS = pd.Timestamp('2026-11-30')
SEGUNDA_TELCO = pd.Timestamp('2025-06-01')      # fecha aproximada de entrada de la segunda telco


def leer(nombre, fechas):
    return pd.read_csv(DATOS / f'{nombre}.csv', sep=';', encoding='utf-8-sig', parse_dates=fechas)


todos = leer('remuneraciones', ['fecha_ingreso', 'fecha_salida'])
todos['id_contrato'] = todos.index
todos['se_fue'] = todos.fecha_salida < todos.fecha_ingreso + pd.DateOffset(months=6)
todos['dias'] = (todos.fecha_salida - todos.fecha_ingreso).dt.days

# Los 843 contratos del análisis
d = todos[todos.fecha_ingreso.between('2024-06-01', '2026-05-31')].copy()
antes, despues = d[d.fecha_ingreso < SEGUNDA_TELCO], d[d.fecha_ingreso >= SEGUNDA_TELCO]

# ---------- 1. REASIGNACIÓN: cuántos puntos de la subida explica ----------
# Supuesto: sin reasignación, esas personas se habrían ido igual que las elegidas para telco.
seleccion = pd.concat([leer('seleccion_daniela', ['fecha_llamado']).assign(elegida_para='banco'),
                       leer('seleccion_javiera', ['fecha_llamado']).assign(elegida_para='telco')])
seleccion = seleccion[seleccion.estado.isin(['queda', 'contratado', 'ok contrato'])]
c = despues.merge(seleccion[['rut', 'fecha_llamado', 'elegida_para']], on='rut')
c = c[(c.fecha_ingreso - c.fecha_llamado).dt.days.between(0, 60)]
reasignadas = c[(c.elegida_para == 'banco') & (c.campana == 'telco')]
elegidas_telco = c[(c.elegida_para == 'telco') & (c.campana == 'telco')]
de_mas = reasignadas.se_fue.sum() - len(reasignadas) * elegidas_telco.se_fue.mean()

telco_antes, telco_despues = antes[antes.campana == 'telco'], despues[despues.campana == 'telco']
subida_telco = 100 * (telco_despues.se_fue.mean() - telco_antes.se_fue.mean())
subida_total = 100 * (despues.se_fue.mean() - antes.se_fue.mean())
print('1. Reasignación')
print(f'   {len(reasignadas)} personas reasignadas; {de_mas:.0f} salidas más que si se fueran como las elegidas para telco')
print(f'   Telco: explica {100 * de_mas / len(telco_despues):.1f} de {subida_telco:.1f} puntos')
print(f'   Total: explica {100 * de_mas / len(despues):.1f} de {subida_total:.1f} puntos')

# ---------- 2. FALTAS SIN AVISO: de quienes faltan, cuántos se van ----------
# Primer mes de cada persona en el reporte del bono, que parte en el tercer mes.
bono = d.merge(leer('reporte_bono', ['mes'])[['rut', 'mes', 'faltas_injustificadas']], on='rut')
bono = bono[(bono.mes >= bono.fecha_ingreso) & (bono.mes <= bono.fecha_salida.fillna(FIN_DATOS))]
bono = bono.sort_values('mes').groupby('id_contrato').first()
falto = bono.faltas_injustificadas >= 1
print('2. Faltas sin aviso')
print(f'   Se van {100 * bono[falto].se_fue.mean():.0f} de cada 100 que faltaron sin avisar y {100 * bono[~falto].se_fue.mean():.0f} de cada 100 que no')

# ---------- 3. EJECUTIVOS ANTIGUOS DE BANCO: cuántos se fueron en cada año ----------
# Antiguos: entraron antes de junio de 2024.
antiguos = todos[(todos.fecha_ingreso < '2024-06-01') & (todos.campana == 'banco')]
print('3. Ejecutivos antiguos de banco')
for inicio, fin in [('2024-06-01', '2025-06-01'), ('2025-06-01', '2026-06-01')]:
    estaban = antiguos[~(antiguos.fecha_salida < inicio)]
    se_fueron = (estaban.fecha_salida < fin).sum()
    print(f'   Desde {inicio}: se fueron {se_fueron} de {len(estaban)} ({100 * se_fueron / len(estaban):.0f}%)')

# ---------- 4. COSTO de las salidas antes de los 6 meses ----------
# Supuestos: sueldo $580.000 (caso); por contratación, $47.000 de analista y $50.000 de capacitadora.
# Costo directo: sueldo pagado durante la capacitación (hasta 3 semanas), sin que la persona alcance a producir.
salidas = d[d.se_fue]
llego = salidas.dias > 0
directo = (salidas.dias.clip(upper=21) * 580000 / 30).sum()
total = directo + len(salidas) * 47000 + llego.sum() * 50000
print('4. Costo de las salidas')
print(f'   Directo: ${directo / 2 / 1e6:.0f} millones al año. Total: ${total / 2 / 1e6:.0f} millones al año')

# ---------- 5. MÁXIMO DE 3 POR GRUPO: cuántos envíos habría evitado ----------
# Grupo: personas que entraron a telco en la misma fecha.
por_grupo = reasignadas.groupby('fecha_ingreso').size()
print('5. Máximo de 3 por grupo')
print(f'   Habría evitado {(por_grupo - 3).clip(lower=0).sum()} de {por_grupo.sum()} envíos')

# ---------- 6. ROTACIÓN sin contar a quienes no llegaron el primer día ----------
print('6. Sin quienes no llegaron el primer día')
for nombre, g in [('Antes', antes), ('Después', despues)]:
    g = g[g.dias != 0]
    print(f'   {nombre}: {100 * g.se_fue.mean():.0f}%')
s = salidas[llego]
print(f'   Antes de la primera llamada: {(s.dias < 21).sum()} de {len(s)} salidas ({100 * (s.dias < 21).mean():.0f}%)')
