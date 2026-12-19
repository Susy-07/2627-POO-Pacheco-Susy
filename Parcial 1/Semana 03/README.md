# Semana 3: Programación tradicional y POO

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

## Descripción

Este proyecto compara dos formas de resolver el registro y la presentación de
la información básica de una mascota: nombre, especie y edad.

- **Programación tradicional:** utiliza variables y funciones para solicitar
  los datos por teclado y mostrarlos de forma organizada. No utiliza clases ni
  objetos.
- **Programación orientada a objetos (POO):** define la clase `Mascota`, que
  agrupa los atributos `nombre`, `especie` y `edad` con los métodos
  `mostrar_informacion()` y `hacer_sonido()`. El programa principal crea y usa
  dos objetos.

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

Desde esta carpeta, ejecuta uno de estos comandos:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

El programa tradicional solicita los datos de una mascota por teclado. La
versión POO muestra dos ejemplos: Yolii, un perro, y Michi, un gato.

## Reflexión

En la programación tradicional, los datos se guardan en variables y las
funciones reciben esos datos para trabajar con ellos. Es un enfoque directo
para un programa pequeño, aunque al manejar más mascotas habría que pasar los
datos de cada una por separado.

En la POO, la clase `Mascota` agrupa los datos y las acciones relacionadas en
una misma estructura. Cada objeto conserva su propia información y puede
ejecutar sus métodos. Esto facilita organizar y ampliar el programa cuando se
necesita trabajar con varias mascotas. Ambos enfoques pueden resolver el mismo
problema, pero organizan y relacionan los datos de manera diferente.
