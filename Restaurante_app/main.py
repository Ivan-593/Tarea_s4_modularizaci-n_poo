
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

producto1 = Producto(
    "Almuerzo",
    "Para llevar"
)

producto2 = Producto(
    "Plato a la carta",
    "Consumo en el local"
)

cliente1 = Cliente(
    "Ivan",
    "Cliente Frecuente",
    "Transferencia Bancaria"
)

cliente2 = Cliente(
    "María",
    "Cliente Nuevo",
    "Efectivo"
)

restaurante = Restaurante()

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

print("\n=== PRODUCTOS REGISTRADOS ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()