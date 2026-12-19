# Semana 4: Sistema básico de gestión de restaurante

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

## Descripción

Este proyecto representa un restaurante mediante clases de programación
orientada a objetos. Permite registrar productos y clientes, mostrar los
detalles de un pedido y buscar productos por código. `main.py` muestra el menú
de "Sabores de la Casa", los datos de un cliente y el valor total a cancelar.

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

- `modelos/producto.py`: define los datos y la representación de un producto.
- `modelos/cliente.py`: define los datos y la representación de un cliente.
- `servicios/restaurante.py`: administra y permite buscar productos y clientes.
- `main.py`: crea los objetos, los registra y muestra la información.

## Ejecución

Desde la carpeta `Semana 4`, ejecuta:

```bash
python restaurante_app/main.py
```

## Reflexión

La modularización ayuda a encontrar y mantener el código con mayor facilidad.
Separar los modelos del servicio también permite que cada clase tenga una
responsabilidad clara: representar datos o administrar las operaciones del
restaurante.
