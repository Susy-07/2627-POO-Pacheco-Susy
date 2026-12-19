def solicitar_dato(mensaje):
    try:
        return input(mensaje).strip()
    except EOFError:
        raise SystemExit(
            "\nNo se recibieron datos. Ejecuta el programa desde una "
            "terminal interactiva y responde las preguntas."
        ) from None


# Registra los datos de una mascota usando variables y funciones.
def registrar_mascota():
    print("=== Registro de mascota ===")
    nombre = solicitar_dato("Ingrese el nombre: ")
    especie = solicitar_dato("Ingrese la especie: ")
    sexo = solicitar_dato("Ingrese el sexo: ")
    raza = solicitar_dato("Ingrese la raza: ")
    color = solicitar_dato("Ingrese el color: ")

    while True:
        try:
            edad = int(solicitar_dato("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese la edad con un número entero.")

    return nombre, especie, sexo, raza, color, edad


# Presenta de forma ordenada los datos registrados.
def mostrar_informacion(nombre, especie, sexo, raza, color, edad):
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Sexo   : {sexo}")
    print(f"Raza   : {raza}")
    print(f"Color  : {color}")
    print(f"Edad   : {edad} años")


# Ejecuta el registro y muestra el resultado.
def main():
    nombre, especie, sexo, raza, color, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, sexo, raza, color, edad)


if __name__ == "__main__":
    main()
