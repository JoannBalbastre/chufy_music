import random
import sys
import time
import os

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
    if not os.path.exists("eficiencia/graficas"):     # si no existe la carpeta de gráficas
        os.makedirs("eficiencia/graficas")     # la creo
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


def medir_ordenacion(canciones, algoritmo):  # tiempo medio de ordenar la lista por duración, en milisegundos
    total = 0  # aquí sumo el tiempo de todas las repeticiones
    for _ in range(REPETICIONES):  # repito la medida 3 veces
        lista = crear_lista(canciones)  # lista nueva cada vez, porque la anterior ya quedó ordenada
        inicio = time.perf_counter()  # empiezo a contar (después de crear la lista)
        if algoritmo == "INSERCION":  # elijo el algoritmo que me piden
            lista.ordenar_insercion(lambda c: c.duracion)  # inserción de Víctor, ordena por duración
        else:
            lista.ordenar_merge(lambda c: c.duracion)  # mergesort de Víctor, ordena por duración
        total += time.perf_counter() - inicio  # sumo lo que ha tardado esta vez
    return total / REPETICIONES * 1000  # media en segundos, por 1000 para pasar a milisegundos


def experimento_ordenacion():  # experimento 2: compara inserción y mergesort sobre la lista doble
    print("\n2. Inserción y mergesort (milisegundos)")  # título de la tabla
    print(f"{'n':>6} {'datos':>11} {'insercion':>11} {'merge':>9}")  # cabecera de la tabla
    for orden in ["aleatorios", "ordenados", "inversos"]:  # pruebo los tres tipos de datos
        insercion, merge = [], []  # tiempos de cada algoritmo para la gráfica
        for n in TAMANOS:  # para cada tamaño (500 a 8000)
            canciones = crear_canciones(n)  # al crearlas, la duración ya es aleatoria
            if orden == "ordenados":  # si quiero datos ya ordenados
                for i in range(n):
                    canciones[i].duracion = i  # duraciones 0, 1, 2... de menor a mayor
            elif orden == "inversos":  # si quiero datos en orden inverso
                for i in range(n):
                    canciones[i].duracion = n - i  # duraciones n, n-1, n-2... de mayor a menor
            insercion.append(medir_ordenacion(canciones, "INSERCION"))  # mido la inserción
            merge.append(medir_ordenacion(canciones, "MERGE"))  # mido el mergesort con las mismas canciones
            print(f"{n:>6} {orden:>11} {insercion[-1]:>11.2f} {merge[-1]:>9.2f}")  # fila de la tabla
        guardar_grafica(f"2_ordenacion_{orden}.png", f"Inserción y mergesort, datos {orden}",  # una gráfica por tipo de datos
                        [("inserción", TAMANOS, insercion),
                         ("mergesort", TAMANOS, merge)], "milisegundos")


def medir_duracion(funcion):  # tiempo medio de calcular la duración total, en microsegundos
    inicio = time.perf_counter()  # empiezo a contar
    for _ in range(100):  # la llamo 100 veces porque una sola es demasiado rápida para medirla bien
        funcion()  # ejecuto la función que me pasan (recursiva o iterativa)
    return (time.perf_counter() - inicio) / 100 * 1000000  # media de una llamada, por 1000000 para pasar a microsegundos


def experimento_duracion():  # experimento 3: compara la duración recursiva (D1) con la iterativa
    print("\n3. Duración total recursiva e iterativa (microsegundos)")  # título de la tabla
    print("Límite de recursión de Python:", sys.getrecursionlimit())  # muestro el límite (normalmente 1000)
    print(f"{'n':>6} {'recursiva':>10} {'iterativa':>10}")  # cabecera de la tabla
    tamanos = [100, 200, 400] + TAMANOS  # añado tamaños pequeños para tener puntos de la recursiva antes de que falle
    recursiva, iterativa = [], []  # tiempos de cada versión
    tamanos_rec = []  # tamaños en los que la recursiva no falla
    for n in tamanos:  # para cada tamaño
        lista = crear_lista(crear_canciones(n))  # creo la lista doble con n canciones
        iterativa.append(medir_duracion(lista.duracion_total_iter))  # mido la iterativa, que nunca falla
        try:  # intento medir la recursiva
            recursiva.append(medir_duracion(lista.duracion_total_rec))  # mido la recursiva
            tamanos_rec.append(n)  # apunto el tamaño solo si ha funcionado
            print(f"{n:>6} {recursiva[-1]:>10.2f} {iterativa[-1]:>10.2f}")  # fila con los dos tiempos
        except RecursionError:  # si pasa del límite de llamadas, Python lanza este error
            print(f"{n:>6} {'falla':>10} {iterativa[-1]:>10.2f}")  # escribo "falla" en vez del tiempo
    guardar_grafica("3_duracion.png", "Duración total recursiva e iterativa",  # gráfica con las dos líneas
                    [("recursiva", tamanos_rec, recursiva),  # la recursiva solo hasta donde funciona
                     ("iterativa", tamanos, iterativa)], "microsegundos")  # la iterativa con todos los tamaños

def experimento_insertar():  # experimento 4: insertar en medio en la lista doble frente a la lista de Python
    print("\n4. Insertar en medio (microsegundos por inserción)")  # título de la tabla
    print(f"{'n':>6} {'ListaDoble':>11} {'list.insert':>12}")  # cabecera de la tabla
    enlazada, array = [], []  # tiempos de cada estructura para la gráfica
    nueva = Cancion("N", "Nueva", "Artista", 100)  # canción que voy a insertar todo el rato
    for n in TAMANOS:  # para cada tamaño (500 a 8000)
        total_enlazada = 0  # suma de tiempos de la lista doble
        total_array = 0  # suma de tiempos de la lista de Python
        for _ in range(REPETICIONES):  # repito la medida 3 veces
            canciones = crear_canciones(n)  # lista de Python con n canciones
            lista = crear_lista(canciones)  # la misma, pero en una lista doble
            nodo = lista.primero  # empiezo por el primer nodo
            for _ in range(n // 2 - 1):  # avanzo hasta el nodo de en medio (esto no se mide)
                nodo = nodo.sig  # paso al siguiente nodo

            inicio = time.perf_counter()  # empiezo a contar la lista doble
            for _ in range(INSERCIONES):  # hago 100 inserciones
                lista.insertar_despues(nodo, nueva)  # inserto detrás del nodo de en medio, O(1)
            total_enlazada += time.perf_counter() - inicio  # sumo lo que ha tardado

            inicio = time.perf_counter()  # empiezo a contar la lista de Python
            for _ in range(INSERCIONES):  # hago 100 inserciones
                canciones.insert(n // 2, nueva)  # inserto en la posición de en medio, O(n)
            total_array += time.perf_counter() - inicio  # sumo lo que ha tardado
        enlazada.append(total_enlazada / REPETICIONES / INSERCIONES * 1000000)  # media de una inserción, en microsegundos
        array.append(total_array / REPETICIONES / INSERCIONES * 1000000)  # media de una inserción, en microsegundos
        print(f"{n:>6} {enlazada[-1]:>11.3f} {array[-1]:>12.3f}")  # fila de la tabla, con 3 decimales porque los tiempos son muy pequeños
    guardar_grafica("4_insertar_medio.png", "Insertar en medio",  # gráfica con las dos líneas
                    [("insertar_despues", TAMANOS, enlazada),
                     ("list.insert", TAMANOS, array)], "microsegundos")

# Ejecutamos los cuatro experimentos al iniciar el archivo.
if __name__ == "__main__":
    experimento_busqueda()
    experimento_ordenacion()
    experimento_duracion()
    experimento_insertar()
