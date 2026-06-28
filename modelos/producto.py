class Producto:
    def __init__(self, id_producto: int, nombre: str, precio: float, disponible: bool):
        self.id_producto: int = id_producto
        self.nombre: str = nombre
        self.precio: float = precio
        self.disponible: bool = disponible

    def __str__(self) -> str:
        estado: str = "Disponible" if self.disponible else "Agotado"
        return f"[{self.id_producto}] {self.nombre} - ${self.precio:.2f} ({estado})"