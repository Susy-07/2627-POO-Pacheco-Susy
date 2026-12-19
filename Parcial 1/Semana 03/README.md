# Semana 3: Programación tradicional y POO

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

## Descripción

Los programas muestran el nombre, la especie y la edad de una mascota usando
dos enfoques. La versión tradicional también registra sexo, raza y color.

- **Tradicional:** `tradicional.py` solicita los datos por teclado y utiliza
  funciones para registrar y mostrar la información. No define clases.
- **POO:** `mascota.py` define la clase `Mascota`, con los atributos `nombre`,
  `especie` y `edad`, y los métodos `mostrar_informacion()` y
  `hacer_sonido()`. `main.py` crea dos objetos y ejecuta sus métodos.

## Estructura

```text
Semana 03/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Ejecución

Desde esta carpeta, ejecuta el programa que quieras probar en una terminal:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

El programa tradicional requiere que escribas los datos en la terminal cuando
aparezca cada pregunta.

El programa POO utiliza como ejemplos a Bruno (perro) y Shagii (gato).

## Reflexión

La programación tradicional organiza las instrucciones en funciones y trabaja
con los datos recibidos. En POO, la clase agrupa los datos y las acciones de
cada mascota; cada objeto conserva sus atributos y utiliza sus métodos. Ambos
enfoques resuelven el mismo problema, pero organizan el código de forma
diferente.
