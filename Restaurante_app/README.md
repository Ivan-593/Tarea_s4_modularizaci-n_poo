# programa para organizar un programa en módulos

## Autor

Walter Ivan Flores Rivera

## Descripción

El presente repositorio contiene un programa de nombre "Restaurante", el mismo que esta compuesto por la estructura de modelos, servicios y nuestro archivo de ejecucion.

- modelos

cliente.py: Permite definir los atributos que tendra nuestro cliente como: nombre del cliente, tipo de cliente (frecuente o nuevo) y forma de pago (Transferencia bancaria o efectivo).

Producto.py: Es aquella variable para definir los atributos que tendra nuestro producto como: pruducto (Almuerzo, Platos a la carta, etc...) y tipo de consumo (Consumo en el local o para llevar).

- servicios

restaurante.py: Es aquella que se encarga de almacenar las colecciones de clientes y productos, gestionar su registro mediante métodos específicos; define cómo se mostrará un objeto cuando se utiliza la función print().

- main.py: Archivo principal donde se encuentra nuestro codigo y desde donde se importa todos los modulos para ser ejecutado.

## Estructura del proyecto

```text
Restaurante_app/
├── modelos/
│   ├── cliente.py
│   └── producto.py
├── servicios/
│   └── restaurante.py
└── main.py
```

## Reflexión

La modularización de este proyecto demuestra la verdadera utilidad de la programación orientada a objetos en el escalado de software. Separar las entidades de datos (modelos) de la lógica que las gestiona (servicios) da como resultado un código muy organizado, limpio y fácil de mantener.