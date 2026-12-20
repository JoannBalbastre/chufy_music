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

def medir_busqueda(buscar, catalogo, ids):
    """Tiempo medio de una búsqueda, en microsegundos."""
    total = 0
    for _ in range(REPETICIONES):
        inicio = time.perf_counter()
        for id in ids:
            buscar(catalogo, id)
        total += time.perf_counter() - inicio
    return total / REPETICIONES / len(ids) * 1000000


def experimento_busqueda():  # experimento 1: compara la búsqueda secuencial con la binaria
    print("\n1. Búsqueda secuencial y binaria (microsegundos por búsqueda)")  # título de la tabla
    print(f"{'n':>6} {'sec. existe':>12} {'sec. no existe':>15} {'bin. existe':>12} {'bin. no existe':>15}")  # cabecera; :>6 alinea a la derecha con ese ancho
    sec_si, sec_no, bin_si, bin_no = [], [], [], []  # una lista de tiempos para cada línea de la gráfica
    for n in TAMANOS:  # repito el experimento para cada tamaño (500 a 8000)
        catalogo = crear_canciones(n)  # catálogo de n canciones, ya sale ordenado por id
        existentes = []  # ids que sí están
        inexistentes = []  # ids que no están
        for _ in range(BUSQUEDAS):  # preparo 1000 ids de cada tipo
            i = random.randint(0, n - 1)  # posición al azar del catálogo
            existentes.append(f"C{2 * i:05d}")  # el id par de esa posición sí está
            inexistentes.append(f"C{2 * i + 1:05d}")  # el impar de al lado no está, porque solo hay pares
        sec_si.append(medir_busqueda(busqueda_secuencial, catalogo, existentes))  # secuencial, ids que están
        sec_no.append(medir_busqueda(busqueda_secuencial, catalogo, inexistentes))  # secuencial, ids que no están
        bin_si.append(medir_busqueda(busqueda_binaria_iter, catalogo, existentes))  # binaria, ids que están
        bin_no.append(medir_busqueda(busqueda_binaria_iter, catalogo, inexistentes))  # binaria, ids que no están
        print(f"{n:>6} {sec_si[-1]:>12.2f} {sec_no[-1]:>15.2f} {bin_si[-1]:>12.2f} {bin_no[-1]:>15.2f}")  # fila de la tabla; [-1] es el último tiempo y .2f pone 2 decimales
    guardar_grafica("1_busqueda.png", "Búsqueda secuencial y binaria",  # guardo las cuatro líneas en una gráfica
                    [("secuencial, existe", TAMANOS, sec_si),
                     ("secuencial, no existe", TAMANOS, sec_no),
                     ("binaria, existe", TAMANOS, bin_si),
                     ("binaria, no existe", TAMANOS, bin_no)], "microsegundos")

