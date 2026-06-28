from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre: str = nombre
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        self.lista_productos.append(producto)
        print(f"Producto '{producto.nombre}' registrado correctamente.")

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.lista_clientes.append(cliente)
        print(f"Cliente '{cliente.nombre}' registrado correctamente.")

    def mostrar_menu(self) -> None:
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.lista_productos:
            print("No hay productos en el menú.")
        for prod in self.lista_productos:
            print(prod)

    def mostrar_clientes(self) -> None:
        print("\n--- Registro de Clientes ---")
        if not self.lista_clientes:
            print("No hay clientes registrados.")
        for cli in self.lista_clientes:
            print(cli)