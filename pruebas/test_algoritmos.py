# unittest: búsqueda, ordenación, estabilidad
import unittest

from estructuras import ListaDoble
# --- Alejandro: imports ---


# --- Víctor: recursividad y ordenación de la lista ---
class cancion:
    """Canción de prueba con los mismos campos que Cancion."""
    def __init__(self, id, titulo, artista, duracion):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

def lista_con(*canciones):
    """Crea una ListaDoble con esas canciones y devuelve (lista, nodos)."""
    lista = ListaDoble()
    nodos = [lista.insertar_final(c) for c in canciones]
    return lista, nodos


def ids(lista):
    """Ids de la lista recorriéndola hacia delante."""
    resultado = []
    nodo = lista.primero
    while nodo is not None:
        resultado.append(nodo.dato.id)
        nodo = nodo.sig
    return resultado


def ids_hacia_atras(lista):
    """Ids de la lista recorriéndola hacia atrás (comprueba los enlaces ant)."""
    resultado = []
    nodo = lista.ultimo
    while nodo is not None:
        resultado.append(nodo.dato.id)
        nodo = nodo.ant
    return resultado


A = cancion("C1", "Brisa", "Alfa", 200)
B = cancion("C2", "Alba", "Beta", 100)
C = cancion("C3", "Cima", "Alfa", 100)
D = cancion("C4", "Duna", "Beta", 300)


# --- Alejandro: búsquedas y ordenación del catálogo ---



if __name__ == "__main__":
    unittest.main()