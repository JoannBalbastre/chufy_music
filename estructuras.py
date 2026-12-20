class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None


class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self):
        return self.n == 0

    def __len__(self):
        return self.n

    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.ultimo is None:
            self.primero = nuevo
        else:
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo

    
    # --- Joan: insertar_despues, insertar_en, eliminar, buscar, indice ---

    def insertar_despues(self, nodo, dato):
        nuevo = Nodo(dato)

        # Si la lista está vacía, el nuevo nodo será el primero y el último.
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo

        # Si insertamos después del último, actualizamos el final de la lista.
        elif nodo is self.ultimo:
            nuevo.ant = nodo
            nodo.sig = nuevo
            self.ultimo = nuevo

        else:
            # Guardamos el nodo que estaba después del nodo indicado.
            siguiente = nodo.sig

            # Conectamos el nuevo nodo con sus dos vecinos.
            nuevo.ant = nodo
            nuevo.sig = siguiente

            # Actualizamos los enlaces de los nodos vecinos.
            nodo.sig = nuevo
            siguiente.ant = nuevo

        # Actualizamos el número de elementos de la lista.
        self.n += 1
        return nuevo

    def insertar_en(self, i, dato):
        if i < 0 or i > self.n:
            raise IndexError("Índice fuera de rango")

        # Si insertamos al final, aprovechamos el método existente.
        if i == self.n:
            return self.insertar_final(dato)

        # Si insertamos al principio, actualizamos el primer nodo.
        if i == 0:
            nuevo = Nodo(dato)
            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo

        # Recorremos la lista hasta encontrar el nodo anterior a la posición donde queremos insertar.
        nodo = self.primero
        for _ in range(i - 1):
            nodo = nodo.sig

        # Reutilizamos insertar_despues para realizar la inserción.
        return self.insertar_despues(nodo, dato)

    def eliminar(self, nodo):
        if nodo.ant is not None:
            nodo.ant.sig = nodo.sig
        else:
            # Si no tiene anterior, estamos eliminando el primero.
            self.primero = nodo.sig

        # Si tiene un nodo siguiente, actualizamos su enlace anterior.
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            # Si no tiene siguiente, estamos eliminando el último.
            self.ultimo = nodo.ant

        nodo.ant = None
        nodo.sig = None

        # Actualizamos el número de elementos.
        self.n -= 1

        # Devolvemos el dato que contenía el nodo eliminado.
        return nodo.dato

    def buscar(self, id):
        nodo = self.primero

        while nodo is not None:
            # Comprobamos si el ID de la canción coincide con el buscado.
            if nodo.dato.id == id:
                return nodo

            nodo = nodo.sig

        # Si terminamos el recorrido sin encontrarlo, devolvemos None.
        return None

    def indice(self, nodo):
        actual = self.primero
        indice = 0

        while actual is not None:
            # Comprobamos si el nodo actual es el que buscamos.
            if actual == nodo:
                return indice

            # Avanzamos al siguiente nodo y aumentamos el índice.
            actual = actual.sig
            indice += 1

        # Si terminamos el recorrido sin encontrarlo, devolvemos -1.
        return -1
    

    # --- Victor: recursividad y ordenacion ---

    def duracion_total_rec(self):
        """Suma recursiva de las duraciones de todas las canciones (D1)."""
        return self._duracion_desde(self.primero)

    def _duracion_desde(self, nodo):
        # Caso base: fin de la lista.
        if nodo is None:
            return 0
        # Caso general: duración de este nodo + la del resto.
        return nodo.dato.duracion + self._duracion_desde(nodo.sig)

    def duracion_total_iter(self):
        """Suma iterativa de las duraciones (para comparar con D1 en la Parte G)."""
        total = 0
        nodo = self.primero
        while nodo is not None:
            total += nodo.dato.duracion
            nodo = nodo.sig
        return total
 # D2: canciones de un artista
    def canciones_de(self, artista):
        """Ids de las canciones de ese artista, en el orden de la lista (D2)."""
        resultado = []
        self._canciones_desde(self.primero, artista, resultado)
        return resultado

    def _canciones_desde(self, nodo, artista, resultado):
        # Caso base: fin de la lista.
        if nodo is None:
            return
        # Caso general: tratar este nodo y seguir con el resto (así salen en orden).
        if nodo.dato.artista == artista:
            resultado.append(nodo.dato.id)
        self._canciones_desde(nodo.sig, artista, resultado)

# D3: invertir
    def invertir(self):
        """Invierte la lista intercambiando ant y sig en cada nodo, sin crear nodos (D3)."""
        self._invertir_desde(self.primero)
        self.primero, self.ultimo = self.ultimo, self.primero

    def _invertir_desde(self, nodo):
        # Caso base: fin de la lista.
        if nodo is None:
            return
        siguiente = nodo.sig  # guardarlo antes de intercambiar
        nodo.ant, nodo.sig = nodo.sig, nodo.ant
        self._invertir_desde(siguiente)

    # F2: ordenación por inserción reenlazando nodos
    def _desenganchar(self, nodo):
        """Saca el nodo de la lista sin destruirlo ni cambiar n."""
        if nodo.ant is not None:
            nodo.ant.sig = nodo.sig
        else:
            self.primero = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            self.ultimo = nodo.ant
        nodo.ant = None
        nodo.sig = None

    def _enganchar_despues(self, p, nodo):
        """Vuelve a meter un nodo existente detrás de p (al principio si p es None)."""
        if p is None:
            nodo.ant = None
            nodo.sig = self.primero
            if self.primero is not None:
                self.primero.ant = nodo
            else:
                self.ultimo = nodo
            self.primero = nodo
        else:
            nodo.ant = p
            nodo.sig = p.sig
            if p.sig is not None:
                p.sig.ant = nodo
            else:
                self.ultimo = nodo
            p.sig = nodo

    def ordenar_insercion(self, clave):
        """Ordenación por inserción sobre la lista, reenlazando nodos. Estable (F2)."""
        if self.n < 2:
            return
        fin_ordenado = self.primero  # último nodo de la parte ya ordenada
        actual = self.primero.sig
        while actual is not None:
            siguiente = actual.sig
            if clave(fin_ordenado.dato) <= clave(actual.dato):
                fin_ordenado = actual  # ya está en su sitio
            else:
                self._desenganchar(actual)
                p = fin_ordenado.ant
                # '>' estricto: un nodo no adelanta a otro con la misma clave -> ESTABLE
                while p is not None and clave(p.dato) > clave(actual.dato):
                    p = p.ant
                self._enganchar_despues(p, actual)
            actual = siguiente
 # F3 / D5: mergesort sobre la lista
    def ordenar_merge(self, clave):
        """Mergesort recursivo sobre la lista con mezcla iterativa. Estable (F3, D5)."""
        self.primero = self._mergesort(self.primero, clave)
        # Durante el mergesort solo se usan los enlaces sig: reconstruir ant y ultimo.
        anterior = None
        nodo = self.primero
        while nodo is not None:
            nodo.ant = anterior
            anterior = nodo
            nodo = nodo.sig
        self.ultimo = anterior

    def _mergesort(self, cabeza, clave):
        # Caso base: 0 o 1 nodos ya están ordenados.
        if cabeza is None or cabeza.sig is None:
            return cabeza
        # Buscar la mitad con dos punteros (lento avanza 1, rápido avanza 2).
        lento = cabeza
        rapido = cabeza.sig
        while rapido is not None and rapido.sig is not None:
            lento = lento.sig
            rapido = rapido.sig.sig
        derecha = lento.sig
        lento.sig = None  # partir la lista en dos
        # Caso general: ordenar cada mitad y mezclarlas.
        izquierda = self._mergesort(cabeza, clave)
        derecha = self._mergesort(derecha, clave)
        return self._mezclar(izquierda, derecha, clave)

    def _mezclar(self, a, b, clave):
        """Mezcla iterativa de dos listas ordenadas (enlazadas por sig)."""
        cabeza = None
        cola = None
        while a is not None and b is not None:
            # '<=' : ante empate se coge primero el de la izquierda -> ESTABLE
            if clave(a.dato) <= clave(b.dato):
                tomado = a
                a = a.sig
            else:
                tomado = b
                b = b.sig
            if cola is None:
                cabeza = tomado
            else:
                cola.sig = tomado
            cola = tomado
        resto = a if a is not None else b
        if cola is None:
            return resto
        cola.sig = resto
        return cabeza
    
# --- Joan: Pila y Cola ---

class Pila:
    def __init__(self):
        # El tope apunta al último elemento introducido.
        self.tope = None

    def es_vacia(self):
        return self.tope is None

    def apilar(self, dato):
        # Creamos un nodo nuevo que apunta al antiguo tope.
        nuevo = Nodo(dato)
        nuevo.sig = self.tope

        # El nuevo nodo pasa a ser el tope de la pila.
        self.tope = nuevo

    def desapilar(self):
        if self.es_vacia():
            raise IndexError("La pila está vacía")

        # Guardamos el dato y avanzamos el tope al siguiente nodo.
        dato = self.tope.dato
        self.tope = self.tope.sig

        return dato

    def cima(self):
        # Consultamos el último elemento.
        if self.es_vacia():
            raise IndexError("La pila está vacía")

        return self.tope.dato

class Cola:
    def __init__(self):
        self.frente_nodo = None
        self.final_nodo = None
        self.n = 0

    def es_vacia(self):
        return self.frente_nodo is None

    def __len__(self):
        # Devolvemos el número de elementos sin recorrer la cola.
        return self.n

    def encolar(self, dato):
        # Creamos un nodo nuevo que inicialmente no apunta a nadie.
        nuevo = Nodo(dato)

        # Si está vacía, el nuevo nodo será el primero.
        if self.es_vacia():
            self.frente_nodo = nuevo
        else:
            # Conectamos el último nodo con el nuevo.
            self.final_nodo.sig = nuevo

        # Actualizamos el último nodo de la cola.
        self.final_nodo = nuevo
        self.n += 1

    def desencolar(self):
        # No podemos sacar elementos de una cola vacía.
        if self.es_vacia():
            raise IndexError("La cola está vacía")

        # Guardamos el dato del primer nodo.
        dato = self.frente_nodo.dato

        # Avanzamos el frente al siguiente nodo.
        self.frente_nodo = self.frente_nodo.sig
        self.n -= 1

        # Si era el último elemento, la cola vuelve a quedar vacía.
        if self.frente_nodo is None:
            self.final_nodo = None

        return dato

    def frente(self):
        # Consultamos el primer elemento sin eliminarlo.
        if self.es_vacia():
            raise IndexError("La cola está vacía")

        return self.frente_nodo.dato