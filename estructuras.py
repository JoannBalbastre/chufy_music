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

# --- Joan: Pila y Cola ---
