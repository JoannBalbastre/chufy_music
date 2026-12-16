from estructuras import Cola, ListaDoble, Pila


class Reproductor:
    def __init__(self, catalogo):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

