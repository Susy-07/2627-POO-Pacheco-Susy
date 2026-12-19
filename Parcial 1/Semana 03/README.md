# Semana 3: Comparación entre programación tradicional y POO

**Estudiante:** Pacheco Merino Susy Mishell

**Institución:** Universidad Estatal Amazónica (UEA)

## Descripción

El proyecto implementa un sistema sencillo para registrar y mostrar mascotas.
Las dos versiones manejan los mismos datos (nombre, especie y edad), solicitan
información por teclado, validan los campos y permiten registrar dos o más
mascotas.

### Programación tradicional

El archivo `tradicional.py` organiza la solución en funciones para solicitar
texto, validar la edad, registrar mascotas y mostrar el resumen. Guarda los
datos en listas paralelas y no define clases ni crea objetos propios.

### Programación orientada a objetos

El archivo `mascota.py` define la clase `Mascota`. Sus atributos son
`nombre`, `especie` y `edad`; sus métodos son `mostrar_informacion()` y
`hacer_sonido()`. El archivo `main.py` crea dos objetos iniciales, solicita
sus datos y permite registrar más mascotas. Los ejemplos propuestos son Bruno
(perro) y Shagii (gato); se pueden aceptar pulsando Enter o reemplazarlos con
otros datos.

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

Abre una terminal en la carpeta `Semana 03` y ejecuta el programa que quieras
probar:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

En ambos programas se deben registrar al menos dos mascotas. Después, se puede
indicar si se desea añadir más. El sistema valida que nombre y especie no estén
vacíos y que la edad sea un número entero no negativo. La versión POO también
muestra un sonido para algunas especies conocidas y un mensaje general para
las demás.

## Conceptos identificados

- **Variables:** guardan los datos que ingresa el usuario.
- **Funciones:** dividen el registro, la validación y la presentación en
  tareas reutilizables.
- **Clase:** `Mascota` describe qué información y comportamientos tendrán las
  mascotas del programa orientado a objetos.
- **Objetos:** cada instancia de `Mascota` representa una mascota concreta y
  conserva sus propios atributos.
- **Atributos:** `nombre`, `especie` y `edad` almacenan los datos de cada
  mascota.
- **Métodos:** `mostrar_informacion()` y `hacer_sonido()` realizan acciones
  relacionadas con cada objeto.
- **Abstracción:** el programa principal llama a los métodos sin necesitar
  conocer todos los detalles de cómo se presenta la información o se elige el
  sonido.

## Reflexión

La programación tradicional separa el trabajo en funciones y mantiene los
datos en variables. En este ejercicio, las listas paralelas guardan los nombres,
las especies y las edades; las funciones reciben y procesan esa información.
Este enfoque es directo, pero al agregar nuevos datos es necesario mantener
coordinadas las listas y pasar los valores entre las funciones.

En la programación orientada a objetos, la clase `Mascota` agrupa los datos y
las acciones relacionadas. Cada objeto mantiene su propia información, y sus
métodos se encargan de mostrarla o producir un sonido. Así, el programa
principal puede trabajar con cada mascota sin repetir los detalles de esas
acciones.

Los dos programas resuelven el mismo problema y usan funciones para organizar
el flujo, pero la POO relaciona directamente los datos con los comportamientos
de cada mascota. Para una solución pequeña, ambos enfoques son comprensibles;
al crecer el sistema, los objetos ayudan a mantener juntas las partes que
pertenecen a cada entidad.
