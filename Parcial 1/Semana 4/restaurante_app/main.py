from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crea el restaurante y se preparan algunos datos de ejemplo.
    restaurante = Restaurante("Sabores de la Casa")

    productos = (
        Producto("Locro de papa", "Plato principal", 4.50),
        Producto("Jugo de naranjilla", "Bebida", 1.75),
    )
    clientes = (
        Cliente("Ana López", "0991234567"),
        Cliente("Luis Pérez", "0987654321"),
    )
    pedidos = (
        (clientes[0], 3, (productos[0], productos[1])),
        (clientes[1], 5, (productos[0],)),
    )

    # El servicio registra los objetos y muestra la información organizada.
    for producto in productos:
        restaurante.agregar_producto(producto)

    for cliente in clientes:
        restaurante.registrar_cliente(cliente)

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    # Cada pedido relaciona un cliente, una mesa y los productos solicitados.
    print("\nPedidos:")
    for cliente, mesa, productos_pedidos in pedidos:
        nombres_productos = ", ".join(
            producto.nombre for producto in productos_pedidos
        )
        total = sum(producto.precio for producto in productos_pedidos)
        print(f"- Cliente: {cliente.nombre}")
        print(f"  Mesa: {mesa}")
        print(f"  Plato(s): {nombres_productos}")
        print(f"  Total a cancelar: ${total:.2f}")


if __name__ == "__main__":
    main()
