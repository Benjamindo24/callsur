# Prueba: ¿las salidas en capacitación se concentran en algunos grupos? (18-12-2026)
# Usa 02_datos/procesados/grupos_capacitacion.csv (exportado desde la consulta 10 de 03_scripts/analisis_factores.sql).
# Ejecutar desde la carpeta del proyecto: python 03_scripts/prueba_grupos.py

import numpy as np
import pandas as pd

datos = pd.read_csv("02_datos/procesados/grupos_capacitacion.csv")

def simulacion(grupos, repeticiones=20000):
    # Reparte al azar a las mismas personas entre los mismos grupos, como si el grupo no importara,
    # y cuenta cuántas veces sale una dispersión igual o mayor que la real.
    llegaron = grupos["llegaron"].to_numpy()
    salidas_reales = grupos["se_fueron_en_capacitacion"].to_numpy()

    def dispersion(salidas):
        tasa = salidas.sum() / llegaron.sum()
        esperado = llegaron * tasa
        return (((salidas - esperado) ** 2) / esperado + ((salidas - esperado) ** 2) / (llegaron - esperado)).sum()

    observada = dispersion(salidas_reales)
    grupo_de_cada_persona = np.repeat(np.arange(len(llegaron)), llegaron)
    se_fue = np.zeros(llegaron.sum(), dtype=int)
    se_fue[: salidas_reales.sum()] = 1
    azar = np.random.default_rng(0)
    iguales_o_mayores = 0
    for _ in range(repeticiones):
        azar.shuffle(se_fue)
        salidas = np.bincount(grupo_de_cada_persona, weights=se_fue, minlength=len(llegaron))
        iguales_o_mayores += dispersion(salidas) >= observada
    return (iguales_o_mayores + 1) / (repeticiones + 1)

for campana in ["banco", "telco"]:
    grupos = datos[datos["campana"] == campana]
    print(f"{campana}: {len(grupos)} grupos, {grupos['se_fueron_en_capacitacion'].sum()} salidas, p = {simulacion(grupos):.2f}")
