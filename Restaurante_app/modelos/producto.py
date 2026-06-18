class Producto:

    def __init__(self, producto, tipo_consumo):

        # Almacena el nombre del producto.
        self.producto = producto

        # Almacena el tipo de consumo del producto.
        self.tipo_consumo = tipo_consumo

    def mostrar_informacion(self):

        return f"Producto: {self.producto} | Tipo de consumo: {self.tipo_consumo}"

    def __str__(self):
       
        return f"Producto: {self.producto} | Tipo de consumo: {self.tipo_consumo}"