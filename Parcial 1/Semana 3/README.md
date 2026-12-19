# Semana 3: Programación tradicional y POO

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

## Descripción

Los dos programas registran y muestran el nombre, la especie y la edad de una
mascota. El programa tradicional también solicita sexo, raza y color. El
programa POO representa las mascotas mediante objetos de la clase `Mascota`.

## Estructura

```text
Semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Ejecución

Desde esta carpeta, ejecuta en una terminal:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

El programa tradicional solicita los datos por teclado. El programa POO crea a
Bruno, un perro de 2 años, y a Luna, una gata de 5 años.

## Reflexión

La programación tradicional organiza las instrucciones en funciones y pasa
los datos entre ellas. En POO, la clase reúne atributos y métodos relacionados;
cada objeto conserva sus propios datos. Esta abstracción permite usar los
métodos sin detallar su implementación. Ambos enfoques resuelven el mismo
problema, pero organizan la información de forma distinta.
