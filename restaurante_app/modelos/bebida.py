from modelos.producto import Producto

class Bebida(Producto):
    """Clase hija de Producto que incorpora información específica de una bebida."""
    
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str, envase: str) -> None:
        # Invocación al constructor de la clase base (Producto)
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano
        self.envase: str = envase

    def mostrar_informacion(self) -> str:
        """Sobrescribe el método base aplicando polimorfismo sin romper la firma original."""
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.tamano} | Envase: {self.envase}"
