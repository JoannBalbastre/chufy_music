from estructuras import Cola, ListaDoble, Pila
class Reproductor:
    def __init__(self, catalogo):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()
#busqueda en el catalogo para encontrar la cancion  he decidido usar el metodo de ir dicvidiendo por la mitad para no tener que recorrrer toda la lista asi es mas eficiente
#se hace calculando el medio y comprobando el id si es menor que el id de la cancion significa que va a estar a la derecha de la mitad dando asi que pasemos a buscar al siguientede maneta eficieinte
    def _buscar_catalogo(self, id_cancion):
        inicio = 0
        fin = len(self.catalogo) - 1
        while inicio <= fin:
            medio = (inicio + fin) // 2
            cancion = self.catalogo[medio]
            if cancion.id == id_cancion:
                return cancion
            if cancion.id < id_cancion:
                inicio = medio + 1
            else:
                fin = medio - 1
        return None
