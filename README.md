# Sistema de Gestión de Restaurante (POO en Python)

Este proyecto es una aplicación de consola modular construida bajo el paradigma de **Programación Orientada a Objetos (POO)** en Python para la **Semana 5**.

### 👤 Datos del Estudiante
* **Nombre Completo:** Pablo Javier Yanza Delgado
* **Asignatura:** Programación Orientada a Objetos

---

## 🚀 Descripción del Sistema
El sistema representa de forma básica la gestión interna de un restaurante. Permite registrar un catálogo de productos del menú (platos y bebidas) controlando sus precios y disponibilidad, así como llevar un registro de los clientes de la base de datos, identificando si corresponden a clientes frecuentes o regulares.

---

## 📁 Estructura del Repositorio

```text
restaurante_app/
│
├── modelos/               # Capa de entidades (clases base)
│   ├── __init__.py        
│   ├── producto.py        
│   └── cliente.py         
│
├── servicios/             # Capa de lógica de negocio o controladores
│   ├── __init__.py        
│   └── restaurante.py     
│
├── main.py                # Punto de arranque de la app
└── README.md              # Documentación y reflexiones del proyecto