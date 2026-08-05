import numpy as np

def simular_accion():
    # Precios de 100 dias
    precios = np.random.uniform(50.0, 150.0, 100)

    promedio = np.mean(precios)
    maximo = np.max(precios)
    minimo = np.min(precios)

    # Calcular variacion porcentual del primer al ultimo dia
    variacion_total = ((precios[-1] - precios[0]) / precios[0]) * 100
    dias_superiores = np.where(precios > promedio)[0]

    print("Precio promedio de la accion:", round(promedio, 2))
    print("Precio maximo:", round(maximo, 2))
    print("Precio minimo:", round(minimo, 2))
    print("Variacion porcentual:", round(variacion_total, 2), "%")
    print("Dias con precio superior al promedio:", len(dias_superiores))

simular_accion()