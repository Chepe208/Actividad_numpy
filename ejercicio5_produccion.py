import numpy as np

def calcular_produccion():
    # Matriz de 30 dias y 3 lineas
    produccion = np.random.randint(100, 500, size=(30, 3))

    prod_diaria = np.sum(produccion, axis=1)
    # Reorganizar a 4 semanas usando 28 dias
    prod_semanal = np.sum(produccion[:28, :].reshape(4, 7, 3), axis=(1, 2))
    prod_mensual = np.sum(produccion)

    totales_linea = np.sum(produccion, axis=0)
    linea_top = np.argmax(totales_linea) + 1

    print("Produccion diaria:", prod_diaria)
    print("Produccion total del mes:", prod_mensual)
    print("Produccion total por semanas:", prod_semanal)
    print("La linea mas productiva fue la:", linea_top)

calcular_produccion()