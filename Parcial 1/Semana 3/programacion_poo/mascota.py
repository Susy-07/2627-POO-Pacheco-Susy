class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n=== Información de la mascota ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        sonidos = {"perro": "guau", "gato": "miau"}
        sonido = sonidos.get(self.especie.lower(), "un sonido característico")
        print(f"{self.nombre} hace {sonido}.")
