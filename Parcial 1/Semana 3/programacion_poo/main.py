from mascota import Mascota


def main():
    print("=== Mascotas registradas ===")

    mascota1 = Mascota("Bruno", "perro", 2)
    mascota2 = Mascota("Luna", "gato", 5)

    for mascota in (mascota1, mascota2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
