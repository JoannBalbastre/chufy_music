import random
import sys
import time

import matplotlib.pyplot as plt

sys.path.append(".")  # para poder importar los módulos del proyecto

from cancion import Cancion
from estructuras import ListaDoble
from algoritmos import busqueda_secuencial, busqueda_binaria_iter


TAMANOS = [500, 1000, 2000, 4000, 8000]
REPETICIONES = 3
BUSQUEDAS = 1000
INSERCIONES = 100


def crear_canciones(n): # crea n canciones ordenadas por id, con ids pares y duración aleatoria
    canciones = []     # lista vacía donde voy guardando las canciones
    for i in range(n):     # creo una canción por cada número de 0 a n - 1
        canciones.append(Cancion(f"C{2 * i:05d}", f"Titulo {i}", "Artista", random.randint(60, 600))) # id: C00000, C00002, C00004... (solo pares), duración aleatoria entre 1 y 10 minutos (60 a 600 segundos)
    return canciones