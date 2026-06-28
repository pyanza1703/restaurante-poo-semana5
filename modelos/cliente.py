class Cliente:
    def __init__(self, id_cliente: int, nombre: str, telefono: str, es_frecuente: bool):
        self.id_cliente: int = id_cliente
        self.nombre: str = nombre
        self.telefono: str = telefono
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        tipo: str = "Cliente Frecuente" if self.es_frecuente else "Cliente Regular"
        return f"Cliente: {self.nombre} (Tel: {self.telefono}) - {tipo}"