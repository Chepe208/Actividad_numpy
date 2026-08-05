import numpy as np

def gestionar_inventario():
    # Matriz de 15 productos por 8 sucursales
    inventario = np.random.randint(0, 50, size=(15, 8))

    total_producto = np.sum(inventario, axis=1)
    total_sucursal = np.sum(inventario, axis=0)

    prod_mayor_stock = np.argmax(total_producto) + 1
    sucursal_menor_stock = np.argmin(total_sucursal) + 1

    # Ubicar celdas en cero con np.where
    filas_agotadas, cols_agotadas = np.where(inventario == 0)

    print("Producto con mayor existencia:", prod_mayor_stock)
    print("Sucursal con menor inventario:", sucursal_menor_stock)
    print("Inventario total:", np.sum(inventario))
    print("Inventario promedio:", round(np.mean(inventario), 2))
    print("Total de productos agotados:", len(filas_agotadas))

gestionar_inventario()