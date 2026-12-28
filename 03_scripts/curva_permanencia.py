# Curva de permanencia (Kaplan-Meier): de cada 100 personas que entran, cuántas siguen mes a mes.
# Usa a todos los que entraron desde junio 2024, también a los recientes: cada persona cuenta
# mientras se la pudo observar (hasta su salida o hasta el 30-11-2026, último dato).
import sys
import pandas as pd

archivo = sys.argv[1] if len(sys.argv) > 1 else '02_datos/procesados/remuneraciones.csv'
fin_datos = pd.Timestamp('2026-11-30')

d = pd.read_csv(archivo, sep=';', parse_dates=['fecha_ingreso', 'fecha_salida'])
d = d[d['fecha_ingreso'] >= '2024-06-01'].copy()
d['se_fue'] = d['fecha_salida'].notna()
d['dias'] = (d['fecha_salida'].fillna(fin_datos) - d['fecha_ingreso']).dt.days

def siguen(grupo, dias_corte):
    # Kaplan-Meier: recorre los días en que hubo salidas y multiplica la proporción que se queda
    prop = 1.0
    for dia in sorted(grupo.loc[grupo['se_fue'] & (grupo['dias'] <= dias_corte), 'dias'].unique()):
        en_riesgo = (grupo['dias'] >= dia).sum()
        salidas = (grupo['se_fue'] & (grupo['dias'] == dia)).sum()
        prop *= 1 - salidas / en_riesgo
    return round(100 * prop, 1)

momentos = {'Entran': -1, 'Día 1 (no llegó)': 0, 'Mes 1': 30, 'Mes 2': 61, 'Mes 3': 91, 'Mes 6': 182, 'Mes 12': 365}
filas = []
for campana in ['banco', 'telco']:
    g = d[d['campana'] == campana]
    fila = {'campaña': campana, 'personas': len(g)}
    for nombre, dias in momentos.items():
        fila[nombre] = 100.0 if dias < 0 else siguen(g, dias)
    filas.append(fila)
tabla = pd.DataFrame(filas)
print('De cada 100 que entran, cuántas siguen:')
print(tabla.to_string(index=False))

# De cada 100 que llegan al mes 6, cuántas se van antes del mes 12
def se_van_entre_6_y_12(grupo):
    return round(100 * (1 - siguen(grupo[grupo['dias'] > 182], 365) / 100))

antes = d['fecha_ingreso'] < '2025-06-01'      # fecha aproximada de entrada de la segunda telco
print('\nDe cada 100 que llegan al mes 6, cuántas se van antes del mes 12:')
for nombre, g in {'entraron antes de junio 2025': d[antes], 'entraron después': d[~antes],
                  'banco': d[d['campana'] == 'banco'], 'telco': d[d['campana'] == 'telco']}.items():
    print(f'  {nombre}: {se_van_entre_6_y_12(g)}')
