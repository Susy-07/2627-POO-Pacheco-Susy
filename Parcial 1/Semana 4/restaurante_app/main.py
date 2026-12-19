from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crea el servicio principal del restaurante.
    restaurante = Restaurante("Sabores de la Casa")

    # Se crean los productos y se registran en el restaurante.
    chancho = Producto("Chancho Hornado", "Plato fuerte", 4.00, "P01")
    gallina = Producto("Gallina Criolla", "Plato fuerte", 6.00, "P02")
    maracuya = Producto("Jugo de Maracuyá", "Bebida", 1.25, "P03")

    restaurante.agregar_producto(chancho)
    restaurante.agregar_producto(gallina)
    restaurante.agregar_producto(maracuya)

    # Se crea y registra un cliente distinto.
    cliente = Cliente(
        "Ana Rodríguez",
        "0981234567",
        "1712345678",
    )
    restaurante.registrar_cliente(cliente)

    mesa = 3

    # Cada pedido se cuenta una sola vez, sin multiplicar los productos.
    pedido = (chancho, gallina, maracuya)
    cantidad_pedidos = len(pedido)
    total = sum(producto.precio for producto in pedido)

    print("\n================= MENÚ DE LA CASA =================")
    print(f"{'Producto':<24}{'Precio':>10}")
    print("-" * 36)
    for producto in restaurante.productos:
        print(f"{producto.nombre:<24}$ {producto.precio:.2f}")

    print("\n================ DATOS DEL CLIENTE ================")
    print(f"Nombre y apellido: {cliente.nombre}")
    print(f"Número de cédula: {cliente.cedula}")
    print(f"Número de teléfono: {cliente.telefono}")
    print(f"Mesa: {mesa}")
    print(f"Pedidos realizados: {cantidad_pedidos}")

    print("\n================= PEDIDOS REALIZADOS =================")
    for producto in pedido:
        print(f"{producto.nombre:<24}$ {producto.precio:.2f}")

    print("-" * 50)
    print(f"{'VALOR A CANCELAR':<35}$ {total:.2f}")


if __name__ == "__main__":
    main()
