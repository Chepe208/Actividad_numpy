import numpy as np

def analizar_encuesta():
    # 500 edades entre 1 y 90 años
    edades = np.random.randint(1, 90, 500)

    promedio = np.mean(edades)
    mediana = np.median(edades)
    maxima = np.max(edades)
    minima = np.min(edades)
    mayores_edad = np.sum(edades >= 18)

    # Moda usando unique de NumPy
    valores, conteos = np.unique(edades, return_counts=True)
    moda = valores[np.argmax(conteos)]

    print("Promedio de edad:", round(promedio, 2))
    print("Mediana de edad:", round(mediana, 2))
    print("Moda de edad:", moda)
    print("Edad maxima:", maxima)
    print("Edad minima:", minima)
    print("Cantidad de mayores de edad:", mayores_edad)

analizar_encuesta()