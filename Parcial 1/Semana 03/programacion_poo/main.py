from mascota import Mascota


# Crea dos objetos y ejecuta los métodos de la clase Mascota.
def main():
    mascota1 = Mascota("Bruno", "perro", 3)
    mascota2 = Mascota("Shagii", "gato", 2)

    for mascota in (mascota1, mascota2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
