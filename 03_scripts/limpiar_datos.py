# Limpia los 5 archivos de 02_datos/crudos y guarda el resultado en 02_datos/procesados.
# Los archivos originales no se modifican.
# Uso, desde la carpeta del proyecto:  python 03_scripts/limpiar_datos.py
import sys
from pathlib import Path
import pandas as pd

BASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
CRUDOS = BASE / '02_datos' / 'crudos'
PROCESADOS = BASE / '02_datos' / 'procesados'
resumen = []      # cuántas filas tocó cada regla


def anotar(archivo, regla, cantidad):
    resumen.append({'archivo': archivo, 'regla': regla, 'filas': int(cantidad)})


# ---------- 1. ABRIR Y ORDENAR: misma forma de escribir en todos los archivos ----------
MESES = {m: i for i, m in enumerate('ene feb mar abr may jun jul ago sep oct nov dic'.split(), 1)}


def leer(nombre, columnas):
    return pd.read_csv(CRUDOS / nombre, sep=';', dtype=str, encoding='utf-8-sig').set_axis(columnas, axis=1)


def ordenar_rut(c):                       # 19.876.543-2 -> 19876543-2
    c = c.str.strip().str.upper().str.replace(r'[.\-\s]', '', regex=True)
    return (c.str[:-1] + '-' + c.str[-1]).where(c.notna())


def ordenar_texto(c):
    return c.str.strip().str.lower()


def ordenar_campana(c):                   # Banco, BCO -> banco / Telco, TEL -> telco
    return ordenar_texto(c).str[0].map({'b': 'banco', 't': 'telco'})


def ordenar_telefono(c):                  # 9 9951 6731 -> +56999516731
    return '+569' + c.str.replace(r'\D', '', regex=True).str[-8:]


def a_numero(c):                          # 85,8 -> 85.8
    return pd.to_numeric(c.str.replace(',', '.'))


rem = leer('remuneraciones.csv', ['rut', 'campana', 'fecha_ingreso', 'fecha_salida', 'tipo_salida', 'motivo_salida'])
rem['fecha_ingreso'] = pd.to_datetime(rem.fecha_ingreso, format='%d/%m/%Y')
rem['fecha_salida'] = pd.to_datetime(rem.fecha_salida, format='%d/%m/%Y')     # vacía = sigue trabajando
rem['tipo_salida'] = ordenar_texto(rem.tipo_salida)                           # incluye "abandono" como quinto tipo
rem['motivo_salida'] = ordenar_texto(rem.motivo_salida)

dan = leer('seleccion_daniela.csv', ['nombre', 'rut', 'telefono', 'fecha_llamado', 'estado', 'campana', 'grupo', 'referido'])
jav = leer('seleccion_javiera.csv', ['rut', 'nombre', 'telefono', 'fecha_llamado', 'estado', 'campana', 'grupo', 'referido'])
dan['fecha_llamado'] = pd.to_datetime(dan.fecha_llamado, format='%d-%m-%Y')
jav['fecha_llamado'] = pd.to_datetime(jav.fecha_llamado, format='%d/%m/%y')
for t in (dan, jav):
    t['telefono'] = ordenar_telefono(t.telefono)
    t['estado'] = ordenar_texto(t.estado)
    t['referido'] = t.referido.map({'R': 'referido'}).fillna('no_se_sabe')    # la R se anotaba solo a veces

cal = leer('calidad_semanal.csv', ['rut', 'fecha_evaluacion', 'semana', 'campana', 'supervisor', 'nota'])
cal['fecha_evaluacion'] = pd.to_datetime(cal.fecha_evaluacion)
cal['nota'] = a_numero(cal.nota)

bon = leer('reporte_bono.csv', ['rut', 'mes', 'campana', 'supervisor', 'nota_calidad', 'llamadas_por_dia',
                                'segundos_por_llamada', 'faltas_justificadas', 'faltas_injustificadas'])
bon['mes'] = pd.to_datetime([f'20{m[-2:]}-{MESES[m[:3]]:02d}-01' for m in bon.mes])
bon['nota_calidad'] = a_numero(bon.nota_calidad)
bon['llamadas_por_dia'] = a_numero(bon.llamadas_por_dia)
partes = bon.segundos_por_llamada.str.split(':', expand=True).astype(int)     # 6:39 -> 399 segundos
bon['segundos_por_llamada'] = partes[0] * 60 + partes[1]

tablas = {'remuneraciones': rem, 'seleccion_daniela': dan, 'seleccion_javiera': jav,
          'calidad_semanal': cal, 'reporte_bono': bon}
for nombre, t in tablas.items():
    anotar(nombre, '0. filas originales', len(t))
    t['rut'] = ordenar_rut(t.rut)
    t['campana'] = ordenar_campana(t.campana)
    t['rut_corregido'] = 'no'

# ---------- 2. FILAS SIN RUT: se apartan, no se borran ----------
apartadas = []
for nombre, t in tablas.items():
    sin_rut = t.rut.isna()
    apartadas.append(t[sin_rut].assign(archivo=nombre, motivo='sin RUT'))
    tablas[nombre] = t[~sin_rut].copy()
    anotar(nombre, '1. sin RUT (apartadas)', sin_rut.sum())


# ---------- 3. RUT MAL ESCRITOS: se corrigen solo con un candidato y una segunda prueba ----------
def rut_valido(rut):                      # compara el dígito escrito con el que da la cuenta
    numero, digito = rut.split('-')
    suma = sum(int(n) * (2 + i % 6) for i, n in enumerate(reversed(numero)))
    correcto = 11 - suma % 11
    return digito == {11: '0', 10: 'K'}.get(correcto, str(correcto))


def dar_vuelta_vecinos(rut):              # todas las formas de intercambiar dos números vecinos
    n, digito = rut.split('-')
    return {n[:i] + n[i + 1] + n[i] + n[i + 2:] + '-' + digito for i in range(len(n) - 1)} - {rut}


ruts_buenos = {r for t in tablas.values() for r in t.rut.unique() if rut_valido(r)}
seleccion = pd.concat([tablas['seleccion_daniela'], tablas['seleccion_javiera']])


def segunda_prueba(nombre, fila, rut):    # ¿otro dato confirma que es la misma persona?
    misma = tablas[nombre][tablas[nombre].rut == rut]
    if nombre == 'calidad_semanal':       # mismo supervisor y campaña, y le falta justo esa semana
        return fila.supervisor in set(misma.supervisor) and fila.campana in set(misma.campana) and fila.semana not in set(misma.semana)
    if nombre == 'reporte_bono':          # mismo supervisor y campaña, y le falta justo ese mes
        return fila.supervisor in set(misma.supervisor) and fila.campana in set(misma.campana) and fila.mes not in set(misma.mes)
    if nombre == 'remuneraciones':        # misma campaña, y la salida calza con el último mes del bono
        bono = tablas['reporte_bono'][tablas['reporte_bono'].rut == rut]          # o el ingreso, con el llamado
        if fila.campana not in set(bono.campana):
            return False
        if pd.notna(fila.fecha_salida):
            ultimo = bono.mes.max()
            return 0 <= (fila.fecha_salida.year - ultimo.year) * 12 + fila.fecha_salida.month - ultimo.month <= 1
        llamado = seleccion[seleccion.rut == rut].fecha_llamado
        return (fila.fecha_ingreso - llamado).dt.days.between(0, 45).any()
    contrato = tablas['remuneraciones'][tablas['remuneraciones'].rut == rut]      # selección: entró poco después del llamado
    return ((contrato.fecha_ingreso - fila.fecha_llamado).dt.days.between(0, 45) & (contrato.campana == fila.campana)).any()


cambios = []
for nombre, t in tablas.items():
    for i, fila in t[~t.rut.map(rut_valido)].iterrows():
        candidatos = [r for r in dar_vuelta_vecinos(fila.rut) if r in ruts_buenos]
        corregible = len(candidatos) == 1 and segunda_prueba(nombre, fila, candidatos[0])
        cambios.append((nombre, i, candidatos[0] if corregible else None))
for nombre, i, rut in cambios:
    if rut:
        tablas[nombre].loc[i, ['rut', 'rut_corregido']] = [rut, 'si']
    else:
        apartadas.append(tablas[nombre].loc[[i]].assign(archivo=nombre, motivo='RUT mal escrito'))
        tablas[nombre] = tablas[nombre].drop(i)
for nombre in tablas:
    anotar(nombre, '2. RUT mal escrito (corregidos)', sum(n == nombre and r is not None for n, _, r in cambios))
    anotar(nombre, '2. RUT mal escrito (apartados)', sum(n == nombre and r is None for n, _, r in cambios))

# ---------- 4. FILAS REPETIDAS: de las idénticas queda una ----------
for nombre, t in tablas.items():
    repetidas = t.duplicated([c for c in t.columns if c != 'rut_corregido'])
    tablas[nombre] = t[~repetidas].copy()
    anotar(nombre, '3. repetidas (eliminadas)', repetidas.sum())
rem, cal, bon = tablas['remuneraciones'], tablas['calidad_semanal'], tablas['reporte_bono']

# ---------- 5. NOTAS: sobre 100 les falta la coma; las vacías quedan vacías ----------
sin_coma = cal.nota > 100
cal['nota_corregida'] = sin_coma.map({True: 'si', False: 'no'})
cal.loc[sin_coma, 'nota'] = cal.nota / 10
anotar('calidad_semanal', '4. nota sin coma (corregidas)', sin_coma.sum())
anotar('calidad_semanal', '5. nota vacía (se dejan vacías)', cal.nota.isna().sum())

# ---------- 6. SALIDA ANTES DEL INGRESO: se estima con la última vez que aparece la persona ----------
imposible = rem.fecha_salida < rem.fecha_ingreso
rem['salida_estimada'] = imposible.map({True: 'si', False: 'no'})
for i in rem.index[imposible]:
    meses = bon[bon.rut == rem.rut[i]].mes
    notas = cal[cal.rut == rem.rut[i]].fecha_evaluacion
    rem.loc[i, 'fecha_salida'] = meses.max() + pd.offsets.MonthEnd(0) if len(meses) else notas.max()
anotar('remuneraciones', '6. salida antes del ingreso (estimadas)', imposible.sum())

# ---------- 7. GUARDAR ----------
PROCESADOS.mkdir(parents=True, exist_ok=True)
for nombre, t in tablas.items():
    anotar(nombre, '7. filas finales', len(t))
    t.to_csv(PROCESADOS / f'{nombre}.csv', sep=';', index=False, encoding='utf-8-sig')
pd.concat(apartadas).dropna(axis=1, how='all').to_csv(PROCESADOS / 'filas_apartadas.csv', sep=';', index=False, encoding='utf-8-sig')
tabla = pd.DataFrame(resumen).pivot(index='regla', columns='archivo', values='filas').fillna(0).astype(int)
tabla.to_csv(PROCESADOS / 'resumen_limpieza.csv', sep=';', encoding='utf-8-sig')
print(tabla.to_string())
