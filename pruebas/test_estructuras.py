import unittest
from types import SimpleNamespace
from estructuras import ListaDoble, Pila, Cola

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

    def test_insertar_despues_casos_borde(self):
        lista = ListaDoble()

        # Insertar en una lista vacía.
        a = lista.insertar_despues(None, "A")

        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, a)
        self.assertEqual(len(lista), 1)

        # Insertar después del último nodo.
        b = lista.insertar_despues(a, "B")

        self.assertIs(a.sig, b)
        self.assertIs(b.ant, a)
        self.assertIs(lista.ultimo, b)

        # Insertar en medio de la lista.
        c = lista.insertar_despues(a, "C")

        self.assertIs(a.sig, c)
        self.assertIs(c.ant, a)
        self.assertIs(c.sig, b)
        self.assertIs(b.ant, c)

        # Comprobar el tamaño y el orden de los nodos.
        self.assertEqual(len(lista), 3)
        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, b)
    
    def test_eliminar_desconecta_nodos(self):
        lista = ListaDoble()

        # Crear una lista con tres nodos.
        a = lista.insertar_final("A")
        b = lista.insertar_final("B")
        c = lista.insertar_final("C")

        # Eliminar el nodo intermedio.
        lista.eliminar(b)

        # Comprobar que sus referencias quedan desconectadas.
        self.assertIsNone(b.ant)
        self.assertIsNone(b.sig)

        # Comprobar que los nodos restantes siguen enlazados.
        self.assertIs(a.sig, c)
        self.assertIs(c.ant, a)
        self.assertEqual(len(lista), 2)

        # Eliminar el primero y comprobar que se actualiza la cabeza.
        lista.eliminar(a)
        self.assertIs(lista.primero, c)
        self.assertIsNone(c.ant)

        # Eliminar el último y comprobar que la lista queda vacía.
        lista.eliminar(c)
        self.assertIsNone(lista.primero)
        self.assertIsNone(lista.ultimo)
        self.assertEqual(len(lista), 0)

    def test_buscar_e_indice_no_encontrados(self):
        lista = ListaDoble()

        # Crear un elemento y añadirlo a la lista.
        dato = SimpleNamespace(id="A")
        nodo = lista.insertar_final(dato)

        # Comprobar que buscar un ID inexistente devuelve None.
        self.assertIsNone(lista.buscar("B"))

        # Comprobar que un nodo que no pertenece a la lista devuelve -1.
        nodo_externo = lista.insertar_final(SimpleNamespace(id="C"))
        lista.eliminar(nodo_externo)

        self.assertEqual(lista.indice(nodo_externo), -1)

        # Comprobar que el nodo original sigue en la posición cero.
        self.assertEqual(lista.indice(nodo), 0)

    def test_insertar_en_indice_mayor_que_tamano(self):
        # Creamos una lista con dos elementos.
        lista = ListaDoble()
        lista.insertar_final("A")
        lista.insertar_final("B")

        # Intentar insertar fuera de los límites debe producir IndexError.
        with self.assertRaises(IndexError):
            lista.insertar_en(3, "C")

        # Comprobamos que la lista no ha cambiado.
        self.assertEqual(len(lista), 2)
        self.assertEqual(lista.primero.dato, "A")
        self.assertEqual(lista.ultimo.dato, "B")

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

class TestCola(unittest.TestCase):

    def test_cola(self):
        cola = Cola()

        # Añadir elementos a la cola.
        cola.encolar("A")
        cola.encolar("B")

        # Comprobar el tamaño y el primer elemento.
        self.assertEqual(len(cola), 2)
        self.assertEqual(cola.frente(), "A")

        # Comprobar que se extraen en orden FIFO.
        self.assertEqual(cola.desencolar(), "A")
        self.assertEqual(cola.desencolar(), "B")

        # Comprobar que la cola queda vacía.
        self.assertTrue(cola.es_vacia())
        self.assertEqual(len(cola), 0)

        # Comprobar que se puede reutilizar después de vaciarla.
        cola.encolar("C")
        self.assertEqual(cola.frente(), "C")
        self.assertEqual(cola.desencolar(), "C")

        # Comprobar los errores al consultar o extraer de una cola vacía.
        vacia = Cola()

        with self.assertRaises(IndexError):
            vacia.desencolar()

        with self.assertRaises(IndexError):
            vacia.frente()

if __name__ == "__main__":
    unittest.main()