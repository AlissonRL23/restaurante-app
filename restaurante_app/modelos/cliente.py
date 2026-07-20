class Cliente:
    """Clase independiente que representa la información de un cliente registrado."""
    
    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion: str = identificacion
        self.nombre: str = nombre
        self.correo: str = correo

    def mostrar_informacion(self) -> str:
        """Retorna una cadena con la información del cliente."""
        return f"ID: {self.identificacion} | Cliente: {self.nombre} | Correo: {self.correo}"
