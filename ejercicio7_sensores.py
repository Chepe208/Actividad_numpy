import numpy as np

def monitorear_sensores():
    # Generar 100 mediciones
    mediciones = np.random.uniform(10.0, 90.0, 100)

    promedio = np.mean(mediciones)
    desviacion = np.std(mediciones)

    # Buscar sensores fuera de rango (menores a 20 o mayores a 70)
    fuera_de_rango = np.where((mediciones < 20.0) | (mediciones > 70.0))[0]
    criticos = np.where(mediciones > 80.0)[0]

    print("Promedio de mediciones:", round(promedio, 2))
    print("Desviacion estandar:", round(desviacion, 2))
    print("Cantidad de sensores fuera de rango:", len(fuera_de_rango))
    print("Cantidad de sensores en estado critico:", len(criticos))

monitorear_sensores()