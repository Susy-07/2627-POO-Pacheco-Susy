class Producto:
    def __init__(self, nombre, categoria, precio, codigo="", disponible=True):
        # Inicializa la información básica de un producto del menú.
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.codigo = codigo
        self.disponible = disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return (
            f"[{self.codigo}] {self.nombre} | Categoría: {self.categoria} "
            f"| Precio: ${self.precio:.2f} | Estado: {estado}"
        )
