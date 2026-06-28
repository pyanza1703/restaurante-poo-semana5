from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def ejecutar_sistema() -> None:
    print("=========================================")
    print("   SISTEMA DE GESTIÓN DE RESTAURANTE     ")
    print("=========================================\n")

    mi_restaurante: Restaurante = Restaurante("Gourmet Modular")

    p1: Producto = Producto(201, "Ceviche Mixto", 15.50, True)
    p2: Producto = Producto(202, "Jugo de Maracuyá", 3.00, True)
    p3: Producto = Producto(203, "Flan de la Casa", 4.50, False)

    print("--- Cargando Catálogo de Productos ---")
    mi_restaurante.registrar_producto(p1)
    mi_restaurante.registrar_producto(p2)
    mi_restaurante.registrar_producto(p3)

    c1: Cliente = Cliente(1, "Luis Alcívar", "0991234567", True)
    c2: Cliente = Cliente(2, "María Elena", "0987654321", False)

    print("\n--- Cargando Registro de Clientes ---")
    mi_restaurante.registrar_cliente(c1)
    mi_restaurante.registrar_cliente(c2)

    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    ejecutar_sistema()