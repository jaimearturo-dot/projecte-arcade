# Proyecto Arcade 👾
## Un mini resumen de los minijuegos hechos en Python =P
Este es un proyecto desarrollado en Python que incluye juegos arcade donde combinamos la lógica condicional, bucles y generación de elecciones aleatorias, donde desarrollamos todo esto en python, este proyecto lo desarrollaremos uniendo 3 archivos para que se ejecuten en un orden especifico *(se ejecuta main, luego se vincula con el archvio de juegos y por ultimo con el robot).*

## Como se ha realizaron los documentos 🗿
**Documento main:** Este archivo (main.py) actúa como el menú principal de la "Mini Máquina Arcade", es importando el módulo externo juegos para conectar al usuario con los distintos modos disponibles tras mostrar las opciones en consola y capturar su elección mediante input(). A través de un bucle while y estructuras condicionales (if / elif / else), el programa dirige el flujo hacia la función correspondiente (janken(), nana() o tragaperras()) o interrumpe la ejecución con break si se introduce una opción no válida.

**Documento robot:** Este archivo (robot.py) define la clase robot, encargada de simular al oponente automatizado en el juego de Piedra, Papel o Tijera mediante programación orientada a objetos. En su interior establece como atributos el nombre "machine" y la lista de jugadas disponibles (game = ["pedra", "paper", "tisora"]), incorporando además el método playing(), que utiliza random.choice() para seleccionar y devolver una jugada aleatoria en cada turno.

**Documento juegos:** Aqui es donde se recopila las siguiente funciones de todos los juegos de aparezcan en el listado de archivo importado *main*.

## Juegos que estan incluidos 🕹️
1. **Piedra, Papel o Tijera:** Enfrentamiento por rondas contra la máquina con sistema de conteo de puntos y evaluación de ganador final.
2. **Adivina el Número:** Juego de lógica para descubrir un número secreto, obiamente nosotros estaremos jugando como el adivinador del numero, y la maquina sera si hemos acertado o no con el numero *(su rango es de 1-100).*
3. **Tragaperras:** Juego de azar en el que el jugador decide si tirar de la palanca en cada turno para generar una combinación aleatoria de tres símbolos, evaluando si logra dos coincidencias o el premio mayor es (*Jackpot*) al sacar los tres iguales.pre