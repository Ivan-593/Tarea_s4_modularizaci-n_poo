
class Cliente:

    def __init__(self, nombre, tipo_cliente, pago):

        self.nombre = nombre
        self.tipo_cliente = tipo_cliente
        self.pago = pago

    def mostrar_informacion(self):

        return f"Cliente: {self.nombre} | Tipo: {self.tipo_cliente} | Pago: {self.pago}"

    def __str__(self):

        return f"Cliente: {self.nombre} | Tipo: {self.tipo_cliente} | Pago: {self.pago}"