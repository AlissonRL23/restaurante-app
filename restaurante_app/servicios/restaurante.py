from typing import List, Optional
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase de servicio encargada de administrar las colecciones y operaciones del sistema."""
    
    def __init__(self) -> None:
        # Se utiliza una única colección para Producto y sus clases derivadas (Bebida)
        self._productos: List[Producto] = []
        self._clientes: List[Cliente] = []

    def _buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        """Método helper interno para validar duplicados de productos."""
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def _buscar_cliente_por_id(self, identificacion: str) -> Optional[Cliente]:
        """Método helper interno para validar duplicados de clientes."""
        for cliente in self._clientes:
            if cliente.identificacion == identificacion:
                return cliente
        return None

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto o bebida garantizando la no duplicidad de códigos."""
        if self._buscar_producto_por_codigo(producto.codigo) is not None:
            return False
        self._productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente garantizando la no duplicidad de identificaciones."""
        if self._buscar_cliente_por_id(cliente.identificacion) is not None:
            return False
        self._clientes.append(cliente)
        return True

    def listar_productos(self) -> List[Producto]:
        """Retorna la lista completa de productos para su impresión externa."""
        return self._productos

    def listar_clientes(self) -> List[Cliente]:
        """Retorna la lista completa de clientes para su impresión externa."""
        return self._clientes
