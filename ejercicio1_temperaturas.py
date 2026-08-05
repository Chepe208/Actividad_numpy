import numpy as np

def analizar_temperaturas():
    # Generar 30 temperaturas aleatorias entre 12 y 35 grados
    temperaturas = np.random.uniform(12.0, 35.0, 30)

    promedio = np.mean(temperaturas)
    maxima = np.max(temperaturas)
    minima = np.min(temperaturas)
    desviacion = np.std(temperaturas)
    varianza = np.var(temperaturas)

    # Buscar posicion del dia mas caluroso y frio
    dia_caluroso = np.argmax(temperaturas) + 1
    dia_frio = np.argmin(temperaturas) + 1

    print("Promedio mensual de temperatura:", round(promedio, 2))
    print("Temperatura maxima:", round(maxima, 2), "en el dia", dia_caluroso)
    print("Temperatura minima:", round(minima, 2), "en el dia", dia_frio)
    print("Desviacion estandar:", round(desviacion, 2))
    print("Varianza:", round(varianza, 2))

analizar_temperaturas()