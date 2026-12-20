# unittest: búsqueda, ordenación, estabilidad
import unittest
import sys

from estructuras import ListaDoble
# --- Alejandro: imports ---
from cancion import Cancion ## importo la clase Cancion para crear canciones de prueba
from algoritmos import (ordenar_insercion_array, busqueda_sequencial, busqueda_binaria_iter, busqueda_binaria_rec) ## importo las funciones de algoritmos.py que voy a probar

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

class TestRecursividad(unittest.TestCase):

    def test_duracion_rec_e_iter_coinciden(self):
        lista, _ = lista_con(A, B, C, D)
        self.assertEqual(lista.duracion_total_rec(), 700)
        self.assertEqual(lista.duracion_total_iter(), 700)

    def test_duracion_lista_vacia(self):
        lista = ListaDoble()
        self.assertEqual(lista.duracion_total_rec(), 0)
        self.assertEqual(lista.duracion_total_iter(), 0)


    def test_canciones_de_en_orden(self):
        lista, _ = lista_con(A, B, C, D)
        self.assertEqual(lista.canciones_de("Alfa"), ["C1", "C3"])
        self.assertEqual(lista.canciones_de("Beta"), ["C2", "C4"])

    def test_canciones_de_artista_inexistente(self):
        lista, _ = lista_con(A, B)
        self.assertEqual(lista.canciones_de("Nadie"), [])
        self.assertEqual(ListaDoble().canciones_de("Alfa"), [])


    def test_invertir(self):
        lista, nodos = lista_con(A, B, C)
        lista.invertir()
        self.assertEqual(ids(lista), ["C3", "C2", "C1"])
        self.assertEqual(ids_hacia_atras(lista), ["C1", "C2", "C3"])
        self.assertIs(lista.primero, nodos[2])  # no se crean nodos nuevos
        self.assertIs(lista.ultimo, nodos[0])
        self.assertIsNone(lista.primero.ant)
        self.assertIsNone(lista.ultimo.sig)

    def test_invertir_vacia_y_un_elemento(self):
        vacia = ListaDoble()
        vacia.invertir()
        self.assertIsNone(vacia.primero)
        self.assertIsNone(vacia.ultimo)
        lista, nodos = lista_con(A)
        lista.invertir()
        self.assertIs(lista.primero, nodos[0])
        self.assertIs(lista.ultimo, nodos[0])

class TestOrdenacionLista(unittest.TestCase):

    def comprobar(self, metodo):
        """Ordena por duración con el método dado y comprueba enlaces y estabilidad."""
        lista, nodos = lista_con(A, B, C, D)
        getattr(lista, metodo)(lambda c: c.duracion)
        # B y C duran lo mismo: B estaba antes, así que debe seguir antes (estable).
        self.assertEqual(ids(lista), ["C2", "C3", "C1", "C4"])
        self.assertEqual(ids_hacia_atras(lista), ["C4", "C1", "C3", "C2"])
        self.assertIsNone(lista.primero.ant)
        self.assertIsNone(lista.ultimo.sig)
        self.assertEqual(len(lista), 4)

    def test_insercion_ordena_y_es_estable(self):
        self.comprobar("ordenar_insercion")

    def test_merge_ordena_y_es_estable(self):
        self.comprobar("ordenar_merge")

    def test_estabilidad_duracion_luego_artista(self):
        """Ordenar por duración y después por artista deja cada artista ordenado por duración."""
        for metodo in ("ordenar_insercion", "ordenar_merge"):
            lista, _ = lista_con(D, A, B, C)
            getattr(lista, metodo)(lambda c: c.duracion)
            getattr(lista, metodo)(lambda c: c.artista)
            self.assertEqual(ids(lista), ["C3", "C1", "C2", "C4"], metodo)


    def test_ordenar_conserva_la_actual(self):
        for metodo in ("ordenar_insercion", "ordenar_merge"):
            lista, nodos = lista_con(A, B, C, D)
            actual = nodos[0]  # C1
            getattr(lista, metodo)(lambda c: c.titulo)
            self.assertIs(actual.dato, A, metodo)  # el nodo sigue teniendo su canción
            self.assertIn(actual, [lista.primero, lista.primero.sig,
                                   lista.ultimo.ant, lista.ultimo])

    def test_ordenar_vacia_y_un_elemento(self):
        for metodo in ("ordenar_insercion", "ordenar_merge"):
            vacia = ListaDoble()
            getattr(vacia, metodo)(lambda c: c.duracion)
            self.assertIsNone(vacia.primero)
            lista, nodos = lista_con(A)
            getattr(lista, metodo)(lambda c: c.duracion)
            self.assertIs(lista.primero, nodos[0])
            self.assertIs(lista.ultimo, nodos[0])

    def test_ordenar_ya_ordenada_e_inversa(self):
        for metodo in ("ordenar_insercion", "ordenar_merge"):
            lista, _ = lista_con(B, A, D)  # 100, 200, 300
            getattr(lista, metodo)(lambda c: c.duracion)
            self.assertEqual(ids(lista), ["C2", "C1", "C4"], metodo)
            lista, _ = lista_con(D, A, B)  # 300, 200, 100
            getattr(lista, metodo)(lambda c: c.duracion)
            self.assertEqual(ids(lista), ["C2", "C1", "C4"], metodo)


class TestLimiteRecursion(unittest.TestCase):

    def test_recursivas_fallan_con_5000_canciones(self):
        """D1 y D3 hacen una llamada por nodo: con 5000 pasan el límite de Python."""
        limite = sys.getrecursionlimit()  # normalmente 1000
        self.assertLess(limite, 5000)
        lista = ListaDoble()
        for i in range(5000):
            lista.insertar_final(cancion("C" + str(i), "T", "A", 100))
        self.assertEqual(lista.duracion_total_iter(), 500000)  # la iterativa funciona
        with self.assertRaises(RecursionError):
            lista.duracion_total_rec()
        with self.assertRaises(RecursionError):
            lista.invertir()

    def test_mergesort_no_falla_con_5000_canciones(self):
        """D5 parte la lista por la mitad: solo unos 13 niveles de recursión."""
        lista = ListaDoble()
        for i in range(5000):
            lista.insertar_final(cancion("C" + str(i), "T", "A", 5000 - i))
        lista.ordenar_merge(lambda c: c.duracion)
        self.assertEqual(lista.primero.dato.duracion, 1)
        self.assertEqual(lista.ultimo.dato.duracion, 5000)







# --- Alejandro: búsquedas y ordenación del catálogo ---

def crear_catalogo(): # crea un catálogo pequeño y desordenado para usarlo en las pruebas
    return [Cancion("C07", "Río", "Marta", 245),        # los ids están desordenados a propósito, para probar la ordenación
            Cancion("C01", "Faros", "Los Faros", 263),
            Cancion("C05", "Cero", "Nube", 198),
            Cancion("C03", "Norte", "Sur", 227)]

class TestCancion(unittest.TestCase):   # pruebas de la clase Cancion

    def test_str(self):     # comprueba que una canción se escribe con el formato del enunciado
        cancion = Cancion("C002", "Luz de marzo", "Los Faros", 212)
        self.assertEqual(str(cancion), "C002 Luz de marzo - Los Faros (3:32)")

    def test_segundos_con_dos_cifras(self):     # comprueba que los segundos salen siempre con dos cifras
        self.assertEqual(str(Cancion("C1", "T", "A", 65)), "C1 T - A (1:05)")
        self.assertEqual(str(Cancion("C1", "T", "A", 9)), "C1 T - A (0:09)")

    def test_mas_de_una_hora(self):     # comprueba el cambio de m:ss a h:mm:ss
        self.assertEqual(str(Cancion("C1", "T", "A", 3599)), "C1 T - A (59:59)")
        self.assertEqual(str(Cancion("C1", "T", "A", 3725)), "C1 T - A (1:02:05)")

class TestOrdenacionCatalogo(unittest.TestCase): # pruebas de la ordenación del catálogo

    def test_ordena_por_id(self):     # comprueba que ordena el catálogo por id
        catalogo = crear_catalogo()         # catálogo desordenado: C07, C01, C05, C03
        ordenar_insercion_array(catalogo, lambda c: c.id)         # ordeno usando el id de cada canción
        self.assertEqual([c.id for c in catalogo], ["C01", "C03", "C05", "C07"])         # saco los ids en el orden en que han quedado y compruebo que están ordenados

    def test_vacio_y_un_elemento(self):     # casos borde: lista vacía y lista con un solo elemento
        vacio = []         # con la lista vacía no tiene que dar error
        ordenar_insercion_array(vacio, lambda c: c.id)
        self.assertEqual(vacio, [])
        uno = [Cancion("C01", "T", "A", 100)]         # con un solo elemento tiene que quedar igual
        ordenar_insercion_array(uno, lambda c: c.id)
        self.assertEqual(uno[0].id, "C01")

    def test_ya_ordenado_e_inverso(self):     # mejor caso (ya ordenada) y peor caso (orden inverso)    
        for numeros in ([1, 2, 3, 4], [4, 3, 2, 1]):         # pruebo con las dos listas, una detrás de otra
            ordenar_insercion_array(numeros, lambda x: x)             # con números la clave es el propio número
            self.assertEqual(numeros, [1, 2, 3, 4])             # las dos tienen que acabar igual


class TestBusquedas(unittest.TestCase): # pruebas de las tres búsquedas (E2, E3 y D4)

    def setUp(self):     # se ejecuta antes de cada test: prepara un catálogo nuevo y ordenado
        self.catalogo = crear_catalogo()
        ordenar_insercion_array(self.catalogo, lambda c: c.id)         # la binaria necesita el catálogo ordenado por id

    def buscar_con_las_tres(self, id):     # función de ayuda: busca el id con las tres búsquedas a la vez
        v = self.catalogo
        return [busqueda_secuencial(v, id),         # devuelve una lista con los tres resultados
                busqueda_binaria_iter(v, id),
                busqueda_binaria_rec(v, id, 0, len(v) - 1)]

    def test_encuentran_todas(self):     # comprueba que las tres encuentran todas las canciones
        for cancion in self.catalogo:         # incluye la primera, la última y las de en medio
            for resultado in self.buscar_con_las_tres(cancion.id):
                self.assertIs(resultado, cancion)                 # tiene que devolver esa misma canción, no otra

    def test_no_existe(self):     # comprueba que devuelven None si el id no existe
        for id in ("C00", "C04", "C99"):         # menor que todos, en medio de dos y mayor que todos
            self.assertEqual(self.buscar_con_las_tres(id), [None, None, None])

    def test_catalogo_vacio(self):     # caso borde: catálogo vacío 
        self.catalogo = []
        self.assertEqual(self.buscar_con_las_tres("C01"), [None, None, None])

if __name__ == "__main__":
    unittest.main()