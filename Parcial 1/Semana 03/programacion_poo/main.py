from mascota import Mascota


# Solicita un texto, permite usar un ejemplo predeterminado y no acepta vacíos.
def solicitar_texto(mensaje, valor_por_defecto=None):
    while True:
        if valor_por_defecto is None:
            entrada = input(f"{mensaje}: ").strip()
        else:
            entrada = input(
                f"{mensaje} [{valor_por_defecto}]: "
            ).strip()

        if entrada:
            return entrada
        if valor_por_defecto is not None:
            return valor_por_defecto

        print("Este dato no puede quedar vacío. Intente nuevamente.")


# Valida la edad antes de entregársela al constructor de Mascota.
def solicitar_edad(valor_por_defecto=None):
    while True:
        if valor_por_defecto is None:
            entrada = input("Edad en años: ").strip()
        else:
            entrada = input(
                f"Edad en años [{valor_por_defecto}]: "
            ).strip()

        if not entrada and valor_por_defecto is not None:
            return valor_por_defecto

        try:
            edad = int(entrada)
        except ValueError:
            print("Ingrese la edad usando un número entero.")
            continue

        if edad < 0:
            print("La edad no puede ser negativa.")
            continue

        return edad


# Pide los datos y crea un objeto con la clase Mascota.
def registrar_mascota(numero, datos_por_defecto=None):
    print(f"\n--- Registro de la mascota {numero} ---")

    if datos_por_defecto is None:
        nombre_por_defecto = None
        especie_por_defecto = None
        edad_por_defecto = None
    else:
        nombre_por_defecto, especie_por_defecto, edad_por_defecto = (
            datos_por_defecto
        )

    nombre = solicitar_texto("Nombre", nombre_por_defecto)
    especie = solicitar_texto("Especie", especie_por_defecto)
    edad = solicitar_edad(edad_por_defecto)

    mascota = Mascota(nombre, especie, edad)
    print(f"Se registró a {mascota.nombre} correctamente.")
    return mascota


# Mantiene la pregunta de continuar hasta recibir una respuesta reconocida.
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


# Usa los métodos de cada objeto para mostrar sus datos y su comportamiento.
def mostrar_mascotas(mascotas):
    print("\n" + "=" * 42)
    print("       RESUMEN DE MASCOTAS")
    print("=" * 42)

    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()

    print("\n" + "=" * 42)
    print(f"Total de mascotas registradas: {len(mascotas)}")


# Registra dos objetos de ejemplo como mínimo y permite añadir más.
def main():
    mascotas = []
    ejemplos = [
        ("Bruno", "perro", 3),
        ("Shagii", "gato", 2),
    ]

    print("SISTEMA DE REGISTRO DE MASCOTAS CON POO")
    print("Puede aceptar los datos sugeridos o escribir otros.")

    for numero, datos in enumerate(ejemplos, start=1):
        mascotas.append(registrar_mascota(numero, datos))

    while preguntar_si_registrar_otra():
        numero = len(mascotas) + 1
        mascotas.append(registrar_mascota(numero))

    mostrar_mascotas(mascotas)


if __name__ == "__main__":
    main()
