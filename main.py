import sys

from cancion import Cancion
from algoritmos import ordenar_insercion_array
from reproductor import Reproductor

def cargar_catalogo(ruta):
    catalogo = []
    fichero = open(ruta, encoding="utf-8")
    lineas = fichero.readlines()
    fichero.close()
    for i in range(1, len(lineas)):  # empezamos en 1 para saltar la cabecera
        partes = lineas[i].strip().split(";")
        if len(partes) == 4:
            cancion = Cancion(partes[0], partes[1], partes[2], int(partes[3]))
            catalogo.append(cancion)
    ordenar_insercion_array(catalogo, lambda c: c.id)  # F1: ordenar por id
    return catalogo

def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")  # para que las tildes salgan bien
    if len(sys.argv) != 3:
        print("Uso: python main.py catalogo.csv comandos.txt")
        return
    catalogo = cargar_catalogo(sys.argv[1])
    reproductor = Reproductor(catalogo)
    fichero = open(sys.argv[2], encoding="utf-8")
    lineas = fichero.readlines()
    fichero.close()
    for linea in lineas:
        linea = linea.strip()
        if linea != "":  # las líneas vacías se ignoran
            reproductor.ejecutar(linea)


main()