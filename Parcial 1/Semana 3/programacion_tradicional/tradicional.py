# Registro de una mascota con programación tradicional.
def registrar_mascota():
    print("=== Registro de mascota ===")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad en años: "))
    sexo = input("Ingrese el sexo: ")
    raza= input("Ingrese la Raza:")
    color= input("Ingrese el color:")
    return nombre, especie, edad, sexo, raza, color


# Muestra los datos recibidos mediante parámetros.
def mostrar_informacion(nombre, especie, edad, sexo, raza, color):
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")
    print(f"Sexo   : {sexo}")
    print(f"Raza   : {raza}")
    print(f"Color  : {color}")


def main():
    nombre, especie, edad, sexo, raza, color = registrar_mascota()
    mostrar_informacion(nombre, especie, edad, sexo, raza, color)


if __name__ == "__main__":
    main()
