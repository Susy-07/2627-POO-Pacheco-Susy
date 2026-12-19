class Cliente:
    def __init__(self, nombre, telefono, cedula="No registrada"):
        # Guarda los datos de identificación y contacto del cliente.
        self.nombre = nombre
        self.telefono = telefono
        self.cedula = cedula

    def __str__(self):
        return f"{self.nombre} (C.I.: {self.cedula}) | Tel: {self.telefono}"
