# Carga los 5 archivos de 02_datos/procesados en la base de datos callsur (MySQL).
# Solo carga si las 4 tablas están vacías, para no duplicar filas.
# Uso, desde la carpeta del proyecto:  python 03_scripts/cargar_datos.py
import csv
from getpass import getpass
from pathlib import Path

import mysql.connector

PROCESADOS = Path(__file__).resolve().parent.parent / '02_datos' / 'procesados'

# ---------- 1. QUÉ ARCHIVO VA A QUÉ TABLA ----------
# En cada tabla: columna del archivo -> columna de MySQL
SELECCION = {c: c for c in ['rut', 'nombre', 'telefono', 'fecha_llamado', 'estado', 'campana',
                            'grupo', 'referido', 'rut_corregido']}
CARGAS = [
    # archivo, tabla, columnas, datos fijos que no vienen en el archivo
    ('remuneraciones', 'remuneraciones',
     {c: c for c in ['rut', 'campana', 'fecha_ingreso', 'fecha_salida', 'tipo_salida', 'motivo_salida',
                     'rut_corregido', 'salida_estimada']}, {}),
    ('calidad_semanal', 'notas_semanales',
     {'rut': 'rut', 'fecha_evaluacion': 'fecha_evaluacion', 'semana': 'semana_desde_ingreso', 'campana': 'campana',
      'supervisor': 'supervisor', 'nota': 'nota_calidad', 'rut_corregido': 'rut_corregido',
      'nota_corregida': 'nota_corregida'}, {}),
    ('reporte_bono', 'reporte_mensual',
     {'rut': 'rut', 'mes': 'mes', 'campana': 'campana', 'supervisor': 'supervisor', 'nota_calidad': 'nota_calidad',
      'llamadas_por_dia': 'llamadas_por_dia', 'segundos_por_llamada': 'tiempo_promedio_atencion_seg',
      'faltas_justificadas': 'dias_faltados_justificados', 'faltas_injustificadas': 'dias_faltados_injustificados',
      'rut_corregido': 'rut_corregido'}, {}),
    ('seleccion_daniela', 'seleccion_anterior', SELECCION, {'analista': 'Daniela Soto'}),
    ('seleccion_javiera', 'seleccion_anterior', SELECCION, {'analista': 'Javiera Fuentes'}),
]

# ---------- 2. CONECTARSE (la clave se escribe cada vez; no queda guardada) ----------
conexion = mysql.connector.connect(host='localhost', user='root', database='callsur',
                                   password=getpass('Clave de MySQL (no se ve al escribir): '))
cursor = conexion.cursor()


def contar(tabla):
    cursor.execute(f'SELECT COUNT(*) FROM {tabla}')
    return cursor.fetchone()[0]


tablas = list(dict.fromkeys(tabla for _, tabla, _, _ in CARGAS))
con_datos = [tabla for tabla in tablas if contar(tabla) > 0]
if con_datos:
    raise SystemExit(f'No se cargó nada: ya tienen datos {", ".join(con_datos)}')

# ---------- 3. CARGAR: una casilla vacía del archivo pasa a ser NULL ----------
for archivo, tabla, columnas, fijos in CARGAS:
    with open(PROCESADOS / f'{archivo}.csv', encoding='utf-8-sig', newline='') as f:
        filas = [[fila[c] or None for c in columnas] + list(fijos.values()) for fila in csv.DictReader(f, delimiter=';')]
    destino = list(columnas.values()) + list(fijos)
    cursor.executemany(f'INSERT INTO {tabla} ({", ".join(destino)}) VALUES ({", ".join(["%s"] * len(destino))})', filas)
    print(f'{archivo} -> {tabla}')

# ---------- 4. GUARDAR: recién aquí queda en la base; si algo falla antes, no se carga nada ----------
conexion.commit()
conexion.close()
print('Carga terminada')
