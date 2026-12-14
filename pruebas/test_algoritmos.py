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
