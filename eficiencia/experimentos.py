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

def crear_lista(canciones): # pasa una lista de Python con canciones a una ListaDoble
    lista = ListaDoble()     # creo una lista doble vacía
    for cancion in canciones:     # recorro las canciones en orden
        lista.insertar_final(cancion)         # añado cada una al final, así se mantiene el mismo orden
    return lista

def guardar_grafica(fichero, titulo, curvas, unidad): # dibuja una gráfica con varias líneas y la guarda como imagen
    plt.figure()     # empiezo una gráfica nueva
    for nombre, tamanos, tiempos in curvas:     # dibujo una línea por cada curva
        plt.plot(tamanos, tiempos, marker="o", label=nombre)         # eje x: tamaños, eje y: tiempos; marker="o" pinta un punto en cada medida
    plt.title(titulo)     # título de arriba
    plt.xlabel("n (canciones)")     # nombre del eje x
    plt.ylabel(f"tiempo ({unidad})")     # nombre del eje y, con la unidad (milisegundos o microsegundos)
    plt.legend()     # cuadro que dice qué color es cada línea (usa los label)
    plt.grid()     # cuadrícula de fondo para leer mejor los valores
    plt.savefig("eficiencia/graficas/" + fichero)     # guardo la imagen en la carpeta de gráficas
    plt.close()     # cierro la gráfica para que no se mezcle con la siguiente

