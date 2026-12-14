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


# --- Joan: Pila y Cola ---
