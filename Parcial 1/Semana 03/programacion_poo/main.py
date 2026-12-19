from mascota import Mascota


# Crea dos objetos de la clase Mascota.
def main():
    mascotas = [
        Mascota("Yolii", "perro", 3),
        Mascota("Michi", "gato", 2),
    ]

    # Cada objeto muestra su información y realiza su comportamiento.
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
