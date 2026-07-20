class Producto:
    """Clase base que representa un producto general del restaurante."""
    
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo: str = codigo
        self.nombre: str = nombre
        self.categoria: str = categoria
        self.precio: float = precio

    def mostrar_informacion(self) -> str:
        """Retorna una cadena con la información detallada del producto."""
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - Precio: ${self.precio:.2f}"
