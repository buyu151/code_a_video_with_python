# Code a video with Python

Code from the Pro Scientia episode **"Make videos with Python: 15 lines of code, then let AI do the rest"** (Nico's AI Lab #6).
Watch the video: https://www.youtube.com/watch?v=HKPThyRUjQo

Español más abajo.

A video is just pictures shown fast, and a picture is just a grid of numbers. So if you can write a loop, you can make a video.

## Setup

You need Python 3 ([python.org](https://www.python.org)). Then, in a terminal:

```
pip install -r requirements.txt
```

## The files

| File | What it does | Run it |
| --- | --- | --- |
| `ball.py` | 13 lines: an orange ball rolls across a dark screen. 90 frames, 3 seconds. | `python ball.py` → `ball.mp4` |
| `ball2.py` | The same ball, with easing, a bounce and a title that fades in. One extra line each. | `python ball2.py` → `ball2.mp4` |
| `ball_manim.py` | The same animation in [Manim](https://www.manim.community), the tool behind 3Blue1Brown's videos. | `pip install manim`, then `manim -pqh ball_manim.py Ball` |
| `agent/brief.txt` | The one-paragraph brief given to an AI coding agent in the video. | |
| `agent/intro.py` | The 10-second dot-grid intro the agent wrote from that brief (after its own fixes and three notes). | `python agent/intro.py --text HELLO --out intro.mp4` |

## Homework

Copy `ball.py`, run it, then change one thing: the colour, the speed, the size, the direction. Break it, fix it. That's how you learn.

The key idea is `t`: it goes from 0 on the first frame to 1 on the last, so it tells you how far through the animation you are. Any position, size or colour you write as a formula of `t` becomes animation.

## Links

- Pro Scientia: https://proscientia.ai
- Want an automated video pipeline like this for your business? Pro Scientia can set it up for you.

---

# Hacé videos con Python

Código del episodio de Pro Scientia **"Hacé videos con Python: 15 líneas de código y que la IA haga el resto"** (El Lab de IA de Nico #6).

Mirá el video: https://youtu.be/aTWFR6AaqeY

Un video no es más que imágenes que pasan rápido, y una imagen no es más que una grilla de números. Así que si sabés escribir un bucle, podés hacer un video.

## Preparación

Necesitás Python 3 ([python.org](https://www.python.org)). Después, en una terminal:

```
pip install -r requirements.txt
```

## Los archivos

| Archivo | Qué hace | Cómo correrlo |
| --- | --- | --- |
| `ball.py` | 13 líneas: una pelota naranja cruza una pantalla oscura. 90 cuadros, 3 segundos. | `python ball.py` → `ball.mp4` |
| `ball2.py` | La misma pelota, con suavizado, rebote y un título que aparece de a poco. Una línea más cada cosa. | `python ball2.py` → `ball2.mp4` |
| `ball_manim.py` | La misma animación en [Manim](https://www.manim.community), la herramienta detrás de los videos de 3Blue1Brown. | `pip install manim`, después `manim -pqh ball_manim.py Ball` |
| `agent/brief.txt` | El párrafo que le di al agente de programación de IA en el video (en inglés). | |
| `agent/intro.py` | La intro de 10 segundos con grilla de puntos que escribió el agente (después de sus propios arreglos y de mis tres notas). | `python agent/intro.py --text HOLA --out intro.mp4` |

## Tarea

Copiá `ball.py`, correlo, y cambiá una cosa: el color, la velocidad, el tamaño, la dirección. Rompelo y arreglalo. Así se aprende.

La idea clave es `t`: va de 0 en el primer cuadro a 1 en el último, así que te dice por dónde vas en la animación. Cualquier posición, tamaño o color que escribas como fórmula de `t` se convierte en animación.

## Links

- Pro Scientia: https://proscientia.ai
- ¿Querés un sistema de video automatizado como este para tu negocio? Pro Scientia te lo arma.
