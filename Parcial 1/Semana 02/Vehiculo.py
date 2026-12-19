class Vehiculo:
    def __init__(self, marca, modelo, anio, color, combustible):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.combustible = combustible
        self.kilometros_recorridos = 0

    def mostrar_informacion(self):
        print(
            f"{self.marca} {self.modelo} ({self.anio}), color {self.color}. "
            f"Combustible: {self.combustible} litros. "
            f"Kilometros recorridos: {self.kilometros_recorridos}."
        )

    def arrancar(self):
        print(f"El {self.marca} {self.modelo} está en marcha.")

    def recorrer(self, kilometros, combustible_consumido):
        if kilometros <= 0:
            raise ValueError("Los kilometros deben ser mayores que cero.")
        if combustible_consumido <= 0 or combustible_consumido > self.combustible:
            raise ValueError("El combustible consumido no es valido.")

        self.kilometros_recorridos += kilometros
        self.combustible -= combustible_consumido
        print(
            f"Recorrio {kilometros} km y consumio {combustible_consumido} litros. "
            f"Quedan {self.combustible} litros."
        )


vehiculo1 = Vehiculo("Toyota", "Corolla", 2022, "blanco", 50)
vehiculo2 = Vehiculo("Honda", "Civic", 2024, "azul", 40)

vehiculo1.mostrar_informacion()
vehiculo1.arrancar()
vehiculo1.recorrer(120, 10)
vehiculo1.mostrar_informacion()

vehiculo2.mostrar_informacion()
vehiculo2.arrancar()
vehiculo2.recorrer(80, 8)
vehiculo2.mostrar_informacion()
