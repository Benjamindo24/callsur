# ¿Cómo se repartieron los reasignados entre los supervisores de telco?
# Telco, ingresos junio 2025 a mayo 2026, solo quienes llegaron a un equipo (tienen nota de calidad).
import sys
import pandas as pd
from scipy.stats import chi2_contingency

carpeta = sys.argv[1] if len(sys.argv) > 1 else '02_datos/procesados/'
r = pd.read_csv(carpeta + 'remuneraciones.csv', sep=';', parse_dates=['fecha_ingreso', 'fecha_salida'])
r = r.reset_index().rename(columns={'index': 'id_contrato'})
sel = pd.concat([
    pd.read_csv(carpeta + 'seleccion_daniela.csv', sep=';').assign(analista='daniela'),
    pd.read_csv(carpeta + 'seleccion_javiera.csv', sep=';').assign(analista='javiera'),
])
sel['fecha_llamado'] = pd.to_datetime(sel['fecha_llamado'])
sel = sel[sel['estado'].isin(['queda', 'contratado', 'ok contrato'])]
notas = pd.read_csv(carpeta + 'calidad_semanal.csv', sep=';', parse_dates=['fecha_evaluacion'])

t = r[(r['campana'] == 'telco') & r['fecha_ingreso'].between('2025-06-01', '2026-05-31')]
# selección: llamado en los 60 días anteriores al ingreso
t = t.merge(sel[['rut', 'fecha_llamado', 'analista']], on='rut')
t = t[(t['fecha_llamado'] <= t['fecha_ingreso']) & (t['fecha_llamado'] >= t['fecha_ingreso'] - pd.Timedelta(days=60))]
# supervisor: primera nota dentro del contrato
t = t.merge(notas[['rut', 'fecha_evaluacion', 'supervisor']], on='rut')
fin = t['fecha_salida'].fillna(pd.Timestamp('2026-11-30'))
t = t[(t['fecha_evaluacion'] >= t['fecha_ingreso']) & (t['fecha_evaluacion'] <= fin)]
t = t.sort_values('fecha_evaluacion').groupby('id_contrato').first().reset_index()
t['reasignado'] = t['analista'] == 'daniela'
t['se_fue'] = t['fecha_salida'] < t['fecha_ingreso'] + pd.DateOffset(months=6)

tabla = t.groupby('supervisor').agg(
    llegaron=('id_contrato', 'size'),
    reasignados=('reasignado', 'sum'),
    se_fueron=('se_fue', 'sum'),
)
tabla['pct_reasignados'] = (100 * tabla['reasignados'] / tabla['llegaron']).round(0)
tabla['pct_se_fue'] = (100 * tabla['se_fueron'] / tabla['llegaron']).round(0)
no_reas = t[~t['reasignado']].groupby('supervisor')['se_fue'].agg(['size', 'mean'])
tabla['pct_se_fue_sin_reasignados'] = (100 * no_reas['mean']).round(0)
print('Total:', len(t), 'personas,', int(t['reasignado'].sum()), 'reasignadas',
      f"({100 * t['reasignado'].mean():.0f}%)")
print(tabla.sort_values('pct_se_fue', ascending=False).to_string())
p = chi2_contingency(pd.crosstab(t['supervisor'], t['reasignado']))[1]
print('¿Reparto parejo de reasignados entre supervisores? p =', round(p, 3))
print('Correlación entre % reasignados y % que se fue (por supervisor):',
      round(tabla['pct_reasignados'].corr(tabla['pct_se_fue']), 2))
