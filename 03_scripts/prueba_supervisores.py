# Prueba: ¿las diferencias entre supervisores de telco son más grandes de lo que daría el azar? (18-12-2026)
# Usa 02_datos/procesados/supervisores_telco.csv (exportado desde la consulta 2 de 03_scripts/analisis_factores.sql).
# Ejecutar desde la carpeta del proyecto: python 03_scripts/prueba_supervisores.py

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency

datos = pd.read_csv("02_datos/procesados/supervisores_telco.csv")
llegaron = datos["llegaron"].to_numpy()
se_fueron = datos["se_fueron"].to_numpy()
tabla = np.column_stack([se_fueron, llegaron - se_fueron])

# 1. Prueba chi-cuadrado
chi2, p, _, _ = chi2_contingency(tabla)
print(f"Chi-cuadrado: {chi2:.1f}, p = {p:.4f}")

# 2. Simulación: repartir al azar a las mismas personas entre los mismos supervisores,
#    como si el supervisor no importara, y contar cuántas veces sale una dispersión igual o mayor.
def dispersion(salidas):
    tasa = salidas.sum() / llegaron.sum()
    esperado = llegaron * tasa
    return (((salidas - esperado) ** 2) / esperado + ((salidas - esperado) ** 2) / (llegaron - esperado)).sum()

observada = dispersion(se_fueron)
supervisor_de_cada_persona = np.repeat(np.arange(len(llegaron)), llegaron)
se_fue = np.zeros(llegaron.sum(), dtype=int)
se_fue[: se_fueron.sum()] = 1

azar = np.random.default_rng(0)
repeticiones = 20000
iguales_o_mayores = 0
for _ in range(repeticiones):
    azar.shuffle(se_fue)
    salidas = np.bincount(supervisor_de_cada_persona, weights=se_fue, minlength=len(llegaron))
    iguales_o_mayores += dispersion(salidas) >= observada

print(f"Simulación: {iguales_o_mayores} de {repeticiones} repeticiones, p = {(iguales_o_mayores + 1) / (repeticiones + 1):.4f}")
