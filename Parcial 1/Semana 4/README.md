# Semana 4: Sistema básico de gestión de restaurante

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

**Asignatura:** Programación Orientada a Objetos

## Descripción del proyecto

Este proyecto implementa un sistema básico de gestión para el restaurante
**"Sabores de la Casa"** utilizando Programación Orientada a Objetos en Python.

El programa muestra un menú de productos, registra un cliente y presenta la
información de los pedidos realizados. Su finalidad principal es demostrar el
uso de clases, objetos, constructores, atributos, métodos, el método especial
`__str__()` y la comunicación entre módulos.

El proyecto no utiliza una interfaz gráfica ni una base de datos. Los datos
son creados desde el archivo `main.py` y se muestran organizados en la consola.

## Funcionalidades

- Crear y representar productos del restaurante.
- Crear y representar clientes.
- Registrar productos y clientes en una clase administradora.
- Buscar un producto mediante su código.
- Mostrar el menú disponible.
- Mostrar los datos del cliente, la mesa y los pedidos.
- Calcular el valor total a cancelar.

## Ejemplo de datos

El sistema utiliza los siguientes productos:

| Código | Producto | Categoría | Precio |
|--------|----------|-----------|--------|
| P01 | Chancho Hornado | Plato fuerte | $4.00 |
| P02 | Gallina Criolla | Plato fuerte | $6.00 |
| P03 | Jugo de Maracuyá | Bebida | $1.25 |

Los datos de ejemplo del cliente son:

- Nombre: Ana Rodríguez
- Cédula: 1712345678
- Teléfono: 0981234567
- Mesa: 3
- Pedidos realizados: 3
- Valor total: $11.25

## Estructura del proyecto

```text
Semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada archivo

- `modelos/producto.py`: contiene la clase `Producto`, sus atributos y su
  representación textual mediante `__str__()`.
- `modelos/cliente.py`: contiene la clase `Cliente`, con nombre, cédula y
  teléfono.
- `servicios/restaurante.py`: contiene la clase `Restaurante`, que administra
  los productos y clientes registrados.
- `main.py`: es el punto de entrada del programa. Crea los objetos, agrega
  los productos al servicio y muestra la información en consola.

## Conceptos de POO aplicados

- **Clases y objetos:** representan al restaurante, sus productos y clientes.
- **Constructores:** el método `__init__()` inicializa los atributos.
- **Atributos:** almacenan nombre, categoría, precio, código, cédula y teléfono.
- **Métodos:** permiten registrar, buscar y mostrar objetos.
- **Método `__str__()`:** transforma los objetos en texto legible.
- **Importaciones:** permiten comunicar las clases entre los diferentes módulos.

## Ejecución

Desde la carpeta `Semana 4`, abra una terminal y ejecute:

```bash
python restaurante_app/main.py
```

Una salida correcta debe mostrar el menú, los datos del cliente, los pedidos
realizados y el valor a cancelar.

## Reflexión

La organización modular facilita la comprensión y el mantenimiento del
programa. Al separar los modelos de las operaciones del restaurante, cada
archivo tiene una responsabilidad clara y el código puede modificarse o
ampliarse con mayor facilidad.

Las clases permiten representar elementos reales como productos y clientes,
mientras que el servicio principal se encarga de administrarlos. Esta
separación demuestra la importancia de utilizar responsabilidades claras,
reutilización de código e importaciones dentro de un proyecto orientado a
objetos.
