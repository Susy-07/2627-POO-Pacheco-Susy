# Solicita un texto obligatorio y evita que se guarde vacío.
def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto

        print("Este dato no puede quedar vacío. Intente nuevamente.")


# Solicita una edad entera igual o mayor que cero.
def solicitar_edad():
    while True:
        try:
            edad = int(input("Edad en años: "))
        except ValueError:
            print("Ingrese la edad usando un número entero.")
            continue

        if edad < 0:
            print("La edad no puede ser negativa.")
            continue

        return edad


# Registra los datos en listas paralelas; no se crean clases ni objetos propios.
def registrar_mascota(numero, nombres, especies, edades):
    print(f"\n--- Registro de la mascota {numero} ---")
    nombre = solicitar_texto("Nombre: ")
    especie = solicitar_texto("Especie: ")
    edad = solicitar_edad()

    nombres.append(nombre)
    especies.append(especie)
    edades.append(edad)
    print(f"Se registró a {nombre} correctamente.")


# Pregunta si se desea ingresar otra mascota y valida la respuesta.
def preguntar_si_registrar_otra():
    while True:
        respuesta = input(
            "\n¿Desea registrar otra mascota? (s/n): "
        ).strip().lower()

        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False

        print("Responda con 's' para sí o 'n' para no.")


# Muestra todos los registros usando la misma posición de cada lista.
def mostrar_mascotas(nombres, especies, edades):
    print("\n" + "=" * 42)
    print("       MASCOTAS REGISTRADAS")
    print("=" * 42)

    for indice in range(len(nombres)):
        print(f"\nMascota número {indice + 1}")
        print(f"  Nombre : {nombres[indice]}")
        print(f"  Especie: {especies[indice]}")
        print(f"  Edad   : {edades[indice]} años")

    print("\n" + "=" * 42)
    print(f"Total de mascotas registradas: {len(nombres)}")


# Ejecuta el registro de al menos dos mascotas y después presenta el resumen.
def main():
    nombres = []
    especies = []
    edades = []

    print("SISTEMA DE REGISTRO DE MASCOTAS")
    print("Registre al menos dos mascotas para completar el ejercicio.")

    while True:
        numero = len(nombres) + 1
        registrar_mascota(numero, nombres, especies, edades)

        if len(nombres) >= 2 and not preguntar_si_registrar_otra():
            break

    mostrar_mascotas(nombres, especies, edades)


if __name__ == "__main__":
    main()
