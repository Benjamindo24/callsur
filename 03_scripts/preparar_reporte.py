# Prepara los datos del reporte de rotación en Power BI: una fila por contrato.
# Uso, desde la carpeta del proyecto:  python 03_scripts/preparar_reporte.py
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / '02_datos' / 'procesados'
FIN_DATOS = pd.Timestamp('2026-11-30')
MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']

d = pd.read_csv(DATOS / 'remuneraciones.csv', sep=';', encoding='utf-8-sig',
                parse_dates=['fecha_ingreso', 'fecha_salida'])
d = d[d.fecha_ingreso >= '2024-06-01'].sort_values('fecha_ingreso').reset_index(drop=True)

# Quienes entraron se agrupan de a 3 meses, desde junio de 2024
d['orden_grupo'] = ((d.fecha_ingreso.dt.year - 2024) * 12 + d.fecha_ingreso.dt.month - 6) // 3 + 1


def nombre_grupo(orden):
    inicio = pd.Period('2024-06', 'M') + (orden - 1) * 3
    fin = inicio + 2
    return f'{MESES[inicio.month - 1]}-{MESES[fin.month - 1]} {fin.year % 100}'


d['grupo_ingreso'] = d.orden_grupo.map(nombre_grupo)

# 1 = sí, 0 = no. Un contrato solo se cuenta si ya pasó el plazo completo.
for meses, nombre in [(6, '6_meses'), (1, '1_mes')]:
    limite = d.fecha_ingreso + pd.DateOffset(months=meses)
    ultimo_mes = FIN_DATOS.to_period('M') - meses
    d[f'cumplio_{nombre}'] = (d.fecha_ingreso.dt.to_period('M') <= ultimo_mes).astype(int)
    d[f'se_fue_{nombre}'] = (d.fecha_salida < limite).astype(int)

dias = (d.fecha_salida - d.fecha_ingreso).dt.days
d['momento_salida'] = ''
se_fue = d.se_fue_6_meses == 1
d.loc[se_fue, 'momento_salida'] = '3. Ya atendiendo'
d.loc[se_fue & (dias < 21), 'momento_salida'] = '2. En capacitación'
d.loc[se_fue & (dias == 0), 'momento_salida'] = '1. No llegó'

d['id_contrato'] = d.index + 1
columnas = ['id_contrato', 'campana', 'fecha_ingreso', 'orden_grupo', 'grupo_ingreso', 'cumplio_6_meses',
            'se_fue_6_meses', 'cumplio_1_mes', 'se_fue_1_mes', 'momento_salida']
d[columnas].to_csv(DATOS / 'reporte_rotacion.csv', index=False, encoding='utf-8-sig')

listos = d[d.cumplio_6_meses == 1]
print(f'{len(d)} contratos; {len(listos)} ya cumplieron 6 meses y {listos.se_fue_6_meses.sum()} se fueron antes')
print((100 * listos.groupby('campana').se_fue_6_meses.mean()).round(1).to_string())
