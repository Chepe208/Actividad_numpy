import numpy as np

def analizar_ventas():
    # Matriz de 12 vendedores por 6 meses
    ventas = np.random.randint(1000, 5000, size=(12, 6))

    ventas_vendedor = np.sum(ventas, axis=1)
    ventas_mes = np.sum(ventas, axis=0)
    promedio_mensual = np.mean(ventas, axis=0)

    mejor_vendedor = np.argmax(ventas_vendedor) + 1
    peor_vendedor = np.argmin(ventas_vendedor) + 1

    print("Ventas totales por vendedor:", ventas_vendedor)
    print("Ventas totales por mes:", ventas_mes)
    print("El mejor vendedor es el numero:", mejor_vendedor)
    print("El peor vendedor es el numero:", peor_vendedor)
    print("Promedio de ventas mensual:", np.round(promedio_mensual, 2))

analizar_ventas()