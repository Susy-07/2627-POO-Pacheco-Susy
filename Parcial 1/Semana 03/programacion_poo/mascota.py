class Mascota:
    """Representa una mascota y reúne sus datos con sus comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Cada instancia conserva sus propios atributos.
        self.nombre = nombre.strip()
        self.especie = especie.strip()
        self.edad = edad

    def mostrar_informacion(self):
        """Presenta los atributos sin que el programa principal los formatee."""
        print("\n" + "-" * 42)
        print("          INFORMACIÓN DE LA MASCOTA")
        print("-" * 42)
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")
        print("-" * 42)

    def hacer_sonido(self):
        """Muestra el sonido conocido de la especie o un mensaje general."""
        sonidos = {
            "perro": "guau",
            "gato": "miau",
            "ave": "pío",
            "pájaro": "pío",
            "vaca": "muuu",
        }
        sonido = sonidos.get(self.especie.strip().lower())

        if sonido:
            print(f"{self.nombre} hace: ¡{sonido}!")
        else:
            print(
                f"{self.nombre} hace un sonido característico "
                f"de la especie {self.especie}."
            )
