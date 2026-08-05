import numpy as np

def procesar_imagen():
    # Matriz 15x15 simulando escala de grises
    imagen = np.random.randint(0, 256, size=(15, 15))

    # Modificar brillo usando clip para no pasar de 255 ni bajar de 0
    brillo_alto = np.clip(imagen + 50, 0, 255)
    brillo_bajo = np.clip(imagen - 50, 0, 255)

    imagen_invertida = 255 - imagen
    imagen_transpuesta = np.transpose(imagen)

    print("Imagen Original (muestra 3x3):\n", imagen[:3, :3])
    print("Imagen con mas brillo (muestra 3x3):\n", brillo_alto[:3, :3])
    print("Imagen con menos brillo (muestra 3x3):\n", brillo_bajo[:3, :3])
    print("Imagen invertida (muestra 3x3):\n", imagen_invertida[:3, :3])
    print("Imagen transpuesta (muestra 3x3):\n", imagen_transpuesta[:3, :3])

procesar_imagen()