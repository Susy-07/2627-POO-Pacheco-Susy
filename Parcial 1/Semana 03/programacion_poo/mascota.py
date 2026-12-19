class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Presenta de forma ordenada los atributos de la mascota.
    def mostrar_informacion(self):
        print("\n=== Información de la mascota ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    # Usa un sonido conocido o una descripción general para otras especies.
    def hacer_sonido(self):
        sonidos = {"perro": "guau", "gato": "miau"}
        sonido = sonidos.get(self.especie.strip().lower())

        if sonido:
            print(f"{self.nombre} hace: ¡{sonido}!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")
