from mascota import Mascota


# Presenta la información y el sonido de una mascota.
def mostrar_mascota(mascota, numero):
    print(f"\n--- Mascota {numero} ---")
    mascota.mostrar_informacion()
    mascota.hacer_sonido()


# Crea dos objetos y muestra lo que puede hacer cada uno.
def main():
    print("SISTEMA DE INFORMACIÓN DE MASCOTAS")

    mascotas = [
        Mascota("Bruno", "perro", 3),
        Mascota("Shagii", "gato", 2),
    ]

    print(f"Se registraron {len(mascotas)} mascotas:")
    for numero, mascota in enumerate(mascotas, start=1):
        mostrar_mascota(mascota, numero)

    print("\nFin del programa.")


if __name__ == "__main__":
    main()
