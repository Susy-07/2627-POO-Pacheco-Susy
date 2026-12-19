class Restaurante:
    def __init__(self, nombre):
        # Inicializa los registros administrados por el restaurante.
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print(f"\nProductos de {self.nombre}:")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print(f"\nClientes de {self.nombre}:")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"- {cliente}")
