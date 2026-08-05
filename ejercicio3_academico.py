import numpy as np

def evaluar_rendimiento():
    # Matriz de 40 estudiantes y 5 asignaturas (notas de 0.0 a 5.0)
    notas = np.random.uniform(0.0, 5.0, size=(40, 5))

    promedio_estudiante = np.mean(notas, axis=1)
    promedio_asignatura = np.mean(notas, axis=0)

    mejor_estudiante = np.argmax(promedio_estudiante) + 1
    peor_estudiante = np.argmin(promedio_estudiante) + 1

    # Contar aprobados y reprobados con mascara booleana
    aprobados = np.sum(promedio_estudiante >= 3.0)
    reprobados = np.sum(promedio_estudiante < 3.0)

    # Impresiones en consola
    print("Promedio de cada estudiante:", np.round(promedio_estudiante, 2))
    print("Promedio por asignatura:", np.round(promedio_asignatura, 2))
    print("Mejor estudiante:", mejor_estudiante, "con nota:", round(promedio_estudiante[mejor_estudiante-1], 2))
    print("Peor estudiante:", peor_estudiante, "con nota:", round(promedio_estudiante[peor_estudiante-1], 2))
    print("Cantidad de estudiantes aprobados:", aprobados)
    print("Cantidad de estudiantes reprobados:", reprobados)

evaluar_rendimiento()