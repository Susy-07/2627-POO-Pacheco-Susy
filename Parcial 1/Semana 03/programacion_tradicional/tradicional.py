# Registra los datos de una mascota usando variables y funciones.
def registrar_mascota():
    print("=== Registro de mascota ===")
    nombre = input("Ingrese el nombre: ").strip()
    especie = input("Ingrese la especie: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad con un número entero.")

    return nombre, especie, edad


# Presenta de forma ordenada los datos registrados.
def mostrar_informacion(nombre, especie, edad):
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")


# Ejecuta el registro y muestra el resultado.
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
