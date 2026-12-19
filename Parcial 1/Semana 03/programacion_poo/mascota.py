class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre.strip()
        self.especie = especie.strip()
        self.edad = edad

    # Muestra los atributos de esta mascota.
    def mostrar_informacion(self):
        print("\n=== Información de la mascota ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    # Muestra un sonido de ejemplo según la especie.
    def hacer_sonido(self):
        sonidos = {"perro": "¡guau!", "gato": "¡miau!"}
        sonido = sonidos.get(self.especie.strip().lower())

        if sonido:
            print(f"{self.nombre} hace {sonido}")
        else:
            print(f"{self.nombre} hace un sonido característico.")
