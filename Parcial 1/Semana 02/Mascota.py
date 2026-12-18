class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, tengo {self.edad} años y soy de la especie {self.especie}.")
    def cumplir_anios(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tienes {self.edad} años.")



mascota1 = Mascota("Yolii", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)


mascota1.presentarse()
mascota1.cumplir_anios()

mascota2.presentarse()
mascota2.cumplir_anios()