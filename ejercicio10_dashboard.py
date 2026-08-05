import numpy as np

def generar_dashboard(matriz):
    print("Reportes de la matriz:")
    print("Dimension de la matriz:", matriz.ndim)
    print("Numero de filas:", matriz.shape[0])
    print("Numero de columnas:", matriz.shape[1] if matriz.ndim > 1 else 1)
    print("Total de datos:", matriz.size)
    print("Maximo:", round(np.max(matriz), 2))
    print("Minimo:", round(np.min(matriz), 2))
    print("Promedio:", round(np.mean(matriz), 2))
    print("Mediana:", round(np.median(matriz), 2))
    print("Varianza:", round(np.var(matriz), 2))
    print("Desviacion estandar:", round(np.std(matriz), 2))

# Matriz de prueba aleatoria
matriz_prueba = np.random.randint(10, 500, size=(6, 5))
generar_dashboard(matriz_prueba)