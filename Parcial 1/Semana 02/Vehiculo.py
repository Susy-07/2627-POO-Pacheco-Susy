class Vehiculo:
    def __init__(self, marca, modelo, anio, color):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color

    def mostrar_informacion(self):
        print(
            f"{self.marca} {self.modelo} ({self.anio}), color {self.color}."
        )

    def arrancar(self):
        print(f"El {self.marca} {self.modelo} está en marcha.")


vehiculo1 = Vehiculo("Toyota", "Corolla", 2022, "blanco")
vehiculo2 = Vehiculo("Honda", "Civic", 2024, "azul")

vehiculo1.mostrar_informacion()
vehiculo1.arrancar()

vehiculo2.mostrar_informacion()
vehiculo2.arrancar()
