#juego del Ahorcado

Descripción del proyecto

El Juego del Ahorcado es un proyecto académico desarrollado utilizando los lenguajes de programación Python y RAPTOR. Su finalidad es aplicar los fundamentos de programación mediante la creación de un juego interactivo en el que el usuario debe descubrir una palabra secreta antes de quedarse sin intentos disponibles.

Las palabras utilizadas durante las partidas se obtienen de un archivo externo denominado diccionario.txt, lo que permite modificar y ampliar el contenido del juego sin necesidad de realizar cambios en el código principal.

Objetivo del sistema

Desarrollar un juego interactivo que permita aplicar estructuras condicionales y repetitivas, manejo de archivos, selección aleatoria de datos y validación de entradas, fortaleciendo los conocimientos adquiridos durante la asignatura de Lógica de Programación.

Tecnologías y herramientas utilizadas
Python: implementación de la lógica y funcionamiento del juego.
RAPTOR: representación y desarrollo del algoritmo mediante diagramas de flujo.
Git: control de versiones del proyecto.
GitHub: almacenamiento y administración del repositorio.

Funcionalidades

El sistema incorpora las siguientes funcionalidades:
Selección aleatoria de palabras desde un archivo externo.
Lectura y almacenamiento de palabras del diccionario.
Disponibilidad de seis vidas por partida.
Ingreso de letras mediante el teclado.
Validación de las entradas del usuario.
Detección de letras ingresadas anteriormente.
Actualización de la palabra conforme se descubren sus letras.
Identificación de las condiciones de victoria y derrota.
Posibilidad de iniciar una nueva partida.
Estructura del repositorio
El repositorio contiene los siguientes archivos:

JuegoAhorcado/
│
├── JuegoAhorcado.py
├── JuegoAhorcado.rap
├── diccionario.txt
├── JuegoAhorcado.png
├── Diagrama de Arquitectura.png
├── README.md
└── .gitignore

Requisitos del sistema

Para ejecutar el proyecto se necesitan los siguientes componentes:
Sistema operativo Windows, Linux o macOS.
Python 3.9 o una versión superior.
Archivo diccionario.txt ubicado en la carpeta del proyecto.
RAPTOR para abrir y ejecutar la versión correspondiente al algoritmo visual.
Instalación y ejecución

Clonar el repositorio

Ejecutar el siguiente comando en una terminal:

git clone https://github.com/caramelocrack/JuegoAhorcado.git

Acceder a la carpeta del proyecto

cd JuegoAhorcado

Ejecutar el programa

python JuegoAhorcado.py

También es posible ejecutar el archivo desde un editor de código compatible con Python.

Instrucciones de uso

Ejecutar el programa.
El sistema seleccionará aleatoriamente una palabra del diccionario.
Ingresar una letra cuando el programa lo solicite.
Si la letra es correcta, aparecerá en la posición correspondiente de la palabra.
Si la letra es incorrecta, se descontará una vida.
Continuar ingresando letras hasta descubrir la palabra o quedarse sin vidas.
Al finalizar la partida, seleccionar si se desea jugar nuevamente.

Diagramas y recursos del proyecto

Diagrama de arquitectura

El siguiente recurso representa la organización general de los componentes del sistema.

Archivo                                          Descripción

JuegoAhorcado.py                                 Contiene el código fuente desarrollado en Python.

JuegoAhorcado.rap                                Contiene el algoritmo elaborado en RAPTOR.

diccionario.txt                                  Almacena las palabras utilizadas durante las partidas.

Diagrama de Arquitectura.png                     Representa la arquitectura del sistema.

JuegoAhorcado.png                                Contiene una imagen complementaria del proyecto.

README.md                                        Presenta la documentación general del repositorio.

Video demostrativo

El siguiente enlace permite acceder al video en el que se explica el desarrollo del proyecto y se demuestra el funcionamiento del Juego del Ahorcado.

https://youtu.be/ANrY_mCUSRU

Repositorio de GitHub

El código fuente y los recursos del proyecto se encuentran disponibles en el siguiente repositorio:

https://github.com/caramelocrack/JuegoAhorcado

Autor

Nombre: Anthonny Tipán

Institución: Universidad Internacional del Ecuador (UIDE).

Asignatura: Lógica de Programación.

Docente: Mgtr. Liliam Aman.

Fecha: 14 de diciembre de 2026.

Proyecto académico Contacto con el Docente.
