import unittest
from types import SimpleNamespace
from estructuras import ListaDoble, Pila


class TestListaDoble(unittest.TestCase):

    def test_lista_doble(self):
        lista = ListaDoble()

        # Crear datos con atributo id, necesario para buscar().
        a_dato = SimpleNamespace(id="A")
        b_dato = SimpleNamespace(id="B")
        c_dato = SimpleNamespace(id="C")

        # Insertar elementos al principio, en medio y al final.
        a = lista.insertar_en(0, a_dato)
        c = lista.insertar_en(1, c_dato)
        b = lista.insertar_en(1, b_dato)

        self.assertEqual(len(lista), 3)
        self.assertEqual(lista.buscar("B").dato.id, "B")
        self.assertEqual(lista.indice(b), 1)
        self.assertEqual(lista.indice(c), 2)

        # Insertar después de un nodo concreto.
        d = lista.insertar_despues(c, "D")
        self.assertIs(lista.ultimo, d)

        # Eliminar el primero, uno intermedio y el último.
        lista.eliminar(a)
        lista.eliminar(b)
        lista.eliminar(d)

        self.assertEqual(len(lista), 1)
        self.assertIs(lista.primero, c)
        self.assertIs(lista.ultimo, c)

        # Eliminar el único nodo y comprobar que queda vacía.
        lista.eliminar(c)
        self.assertTrue(lista.es_vacia())
        self.assertIsNone(lista.primero)
        self.assertIsNone(lista.ultimo)

        # Comprobar que una posición inválida produce un error.
        with self.assertRaises(IndexError):
            lista.insertar_en(-1, "X")

class TestPila(unittest.TestCase):

    def test_pila(self):
        pila = Pila()

        # Añadir elementos a la pila.
        pila.apilar("A")
        pila.apilar("B")

        # Comprobar que el último elemento añadido está arriba.
        self.assertEqual(pila.cima(), "B")

        # Comprobar que se extraen en orden LIFO.
        self.assertEqual(pila.desapilar(), "B")
        self.assertEqual(pila.desapilar(), "A")

        # Comprobar que la pila queda vacía.
        self.assertTrue(pila.es_vacia())

        # Comprobar los errores al consultar o extraer de una pila vacía.
        with self.assertRaises(IndexError):
            pila.desapilar()

        with self.assertRaises(IndexError):
            pila.cima()

if __name__ == "__main__":
    unittest.main()