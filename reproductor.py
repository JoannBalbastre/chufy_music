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
#se hace calculando el medio y comprobando el id si es menor que el id de la cancion significa que va a estar a la derecha de la mitad dando asi una busqueda mas eficiente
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
    CAMPOS = ("titulo", "artista", "duracion")
    ALGORITMOS = ("INSERCION", "MERGE")
#tabla con todos los comandos disponibles escrito de esta forma para que se pueda ver que es cada funcion y que es lo que espera como parametro
#ademas asi se puede ver como hay que escribir el comando para que funcione correctamente y no haya errores
    def _tabla_comandos(self):
        return {
            "AGREGAR": (self._agregar, "uno"),
            "INSERTAR": (self._insertar, "uno"),
            "PEDIR": (self._pedir, "uno"),
            "IR_A": (self._ir_a, "uno"),
            "HISTORIAL": (self._historial, "uno"),
            "BUSCAR_ARTISTA": (self._buscar_artista, "texto"),
            "ORDENAR": (self._ordenar, "texto"),
            "SIGUIENTE": (self._siguiente, "ninguno"),
            "ANTERIOR": (self._anterior, "ninguno"),
            "ELIMINAR": (self._eliminar, "ninguno"),
            "DESHACER": (self._deshacer, "ninguno"),
            "PROCESAR": (self._procesar, "ninguno"),
            "DURACION": (self._duracion, "ninguno"),
            "INVERTIR": (self._invertir, "ninguno"),
            "MOSTRAR": (self._mostrar, "ninguno"),
        }
    def _cancion_o_error(self, id_cancion):
        cancion = self._buscar_catalogo(id_cancion)#comrpobamos si la cancion existe en el catalogo 
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")#si no mostramos error 
        return cancion#si es correcto damos la cancionç
    
     def _sonar(self, nodo):
        self.actual = nodo#guardamos la cancion que esta sonando en el nodo actual
        self.historial.apilar(nodo.dato)#guardamos la cancion en el historial 
        print(f"Sonando: {nodo.dato}")#mostramos la cancion que esta sonando 
    
    def _anadir_al_final(self, cancion):#añadir al final de la cola una cancion 
        nodo = self.lista.insertar_final(cancion)#insertamos al final la cancion
        if self.actual is None:#si no hay ninguna cancion sonando la ponemos como actual
            self.actual = nodo
        return nodo#devolvemos el nodo
    
    def _duracion_texto(self, segundos):#calculamos la duracion de la cancion y la mostramos en horas minutos y segundos 
        horas = segundos // 3600
        minutos = (segundos % 3600) // 60
        seg = segundos % 60
        if horas:
            return f"{horas}:{minutos:02d}:{seg:02d}"
        return f"{minutos}:{seg:02d}"
    
    def _agregar(self, id_cancion):
        cancion = self._cancion_o_error(id_cancion)#buscamos la cancion 
        if cancion is None:#si la cancion ya esta añadida no tocamos la lista y salimos de la funcion
            return
        self._anadir_al_final(cancion)#si no esta la cancion la añadimos
        print(f"Añadida: {cancion}")#mostramos un mensaje de añadida y el nombre de la cancion 

    def _insertar(self, id_cancion):#añadimos una cancion pero despues de la que esta sonando actualmente 
        cancion = self._cancion_o_error(id_cancion)#comrpobamos si la cancion existe en el catalogo
        if cancion is None:#si la cancion ya esta añadida no tocamos la lista y salimos de la funcion
            return
        if self.actual is None:#si no hay ninguna cancion sonando la añadimos al final de la lista
            self._anadir_al_final(cancion)
        else:
            self.lista.insertar_despues(self.actual, cancion)#si no la insertamos despues de la actual
        print(f"Insertada tras la actual: {cancion}")#mostramos un mensaje con la cancion añadida 

    def _pedir(self, id_cancion):
        cancion = self._cancion_o_error(id_cancion)#buscamos la cancion en el catalogo
        if cancion is None:#si la cancion ya esta añadida no tocamos la lista y salimos de la funcion
            return
        self.peticiones.encolar(cancion)#si la cancion existe la añadimos a la cola de peticiones
        print(f"Petición registrada: {id_cancion} (en cola: {len(self.peticiones)})")#mostramos un mensaje confirmando que se ha aladido

    def _procesar(self):
        procesadas = 0
        while not self.peticiones.es_vacia():#se repite hasta que la cola este vacia si esta vacia no hay nada que procesar
            self._anadir_al_final(self.peticiones.desencolar())#scaa la peticion mas antiguade la cola y la inserta al final de la lista de reproduccion
            procesadas += 1#contadro de procesadas aumenta
        print(f"Procesadas {procesadas} peticiones")#mostramos un m ensaje con las canciones procesadas

    def _siguiente(self):
        if self.actual is None:#si esta vacio no mostramos nada 
            print("Lista vacía")
        elif self.actual.sig is None:#si es la ultima mostramos que no hay siguiente y la cancion actual
            print(f"Fin de la lista. Canción actual: {self.actual.dato}")
        else:#se mjestra la siguiente cancion
            self._sonar(self.actual.sig)

    def _anterior(self):
        if self.actual is None:#si esta vacio no mostramos nada
            print("Lista vacía")
        elif self.actual.ant is None:#si es la primera mostramos que no hay anterior y la cancion actual
            print(f"Inicio de la lista. Canción actual: {self.actual.dato}")
        else:#se muestra la cancion anterior
            self._sonar(self.actual.ant)

    def _ir_a(self, id_cancion):
        if self._cancion_o_error(id_cancion) is None:#si la cancion no esta en el catalogo mostramos error y salimos de la funcion
            return
        nodo = self.lista.buscar(id_cancion)#buscamos la cancion en la lista de reproduccion
        if nodo is None:#si no esta en la lista salimos mostrando unn mensaje
            print(f"{id_cancion} no está en la lista")
        else:#si esta en la lista la ponemos
            self._sonar(nodo)

    def _eliminar(self):
        if self.actual is None:#si esta vacia salimos
            print("Lista vacía")
            return
        eliminado = self.actual#guardamos la cancion que vamos a eliminar
        cancion = eliminado.dato#guardamos el dato de la cancion que vamos a eliminar
        posicion = self.lista.indice(eliminado)#guardamos la posicion de la cancion que vamos a eliminar
        nueva = eliminado.sig if eliminado.sig is not None else eliminado.ant#guardamos la siguiente cancion si no hay siguiente guardamos la anterior

        self.deshacer.apilar((cancion, posicion))#guardamos la cancion y su posicion en la pila de deshacer para poder recuperarla en caso de querer hacerlo
        self.lista.eliminar(eliminado)#eliminamos la cancion de la lista de reproduccion
        print(f"Eliminada: {cancion}")#mostramios quye se ha realizad correctamente

        if nueva is None:#si no hay siguiente ni anterior la lista esta vacia y ponemos actual a None
            self.actual = None
            print("Lista vacía")
        else:#si hay siguiente o anterior ponemos la cancion que hemos guardado como nueva como actual y la ponemos a sonar
            self._sonar(nueva)

    def _deshacer(self):
        if self.deshacer.es_vacia():#si esta vacia no hay nada que mostrar 
            print("Nada que deshacer")
            return
        cancion, posicion = self.deshacer.desapilar()#sacamos la ultima cancion eliminada y su posicion
        nodo = self.lista.insertar_en(posicion, cancion)#insertamos la cancion en su posicion original
        if self.actual is None:#si no hay ninguna cancion sonando la ponemos como actual
            self.actual = nodo
        print(f"Restaurada: {cancion} en posición {self.lista.indice(nodo) + 1}")#mostramos que se ha restauradp y donde se ha insertado

    def _buscar_artista(self, artista):
        ids = self.lista.canciones_de(artista)#buscamos las canciones del artista
        if ids:#si hay canciones del artista mostramos un mensaje con todas las canciones encontradas
            print(f"Canciones de {artista}: {', '.join(ids)}")
        else:#si no hay canciones del artista mostramos un mensaje de que no hay 
            print(f"Ninguna canción de {artista}")

    def _duracion(self):
        segundos = self.lista.duracion_total_rec()#calculamos la duracion total de la lista de reproduccion
        print(f"Duración total: {self._duracion_texto(segundos)} "  f"({len(self.lista)} canciones)")#mostramos un texto con la duracion 

    def _ordenar(self, resto):
        partes = resto.split()#dividimos el resto
        if (len(partes) != 2 or partes[0] not in self.CAMPOS#mostrasmos eroro si se han insertado mal los parametros 
                or partes[1] not in self.ALGORITMOS):
            print("Error parámetros de ORDENAR equivocados")#mostramos el mensaje de eeror
            return
        campo, algoritmo = partes#guardamos los parametros en variables
        clave = lambda cancion: getattr(cancion, campo)
        if algoritmo == "INSERCION":#si es insecion la insertamos la cancion en la lista
            self.lista.ordenar_insercion(clave)
        else:#si es merge la ordenamos con merge
            self.lista.ordenar_merge(clave)
        print(f"Lista ordenada por {campo} ({algoritmo})")#y mostramos el mensaje con campo y algoritmo

    def _invertir(self):#invertimos la lista de reproduccion
        self.lista.invertir()
        print("Lista invertida")

    def _historial(self, resto):
        try:#intentamos convertir el resto a un entero para saber cuantas canciones mostrar del historial
            cantidad = int(resto)
        except ValueError:#si hay error mostramos un mensaje de error
            print("argumento no válido")
            return
        if cantidad < 0:#si es negativo mostramos un mensaje de error
            print("argumento no válido")
            return
        temporal = Pila()#guardamos temporamente en una pila
        ids = []#guardamos los ids de las canciones que vamos a mostrar
        while len(ids) < cantidad and not self.historial.es_vacia():#usamos un bucle para ir sacando las canciones del historial
            cancion = self.historial.desapilar()
            ids.append(cancion.id)
            temporal.apilar(cancion)
        while not temporal.es_vacia():#usamos otro bucle para ir devolviendo las canciones al historial
            self.historial.apilar(temporal.desapilar())

        if ids:#mostramos el historial si hay canciones en el historial
            print(f"Historial (últimas {len(ids)}): {', '.join(ids)}")
        else:#si esta vacio mostramos que no hay canciones en el historial
            print("Historial (últimas 0): (vacío)")

    def _mostrar(self):
        if self.lista.es_vacia():#si esta vacia no podemos mostrar nada
            print("(lista vacía)")
            return
        print(f"Lista ({len(self.lista)} canciones):")#mostramos el numero de canciones
        nodo, indice = self.lista.primero, 1#inicializamos el nodo y el indice
        while nodo is not None:#usamos un bucle para ir mostrando las canciones de la lista
            marca = "*" if nodo is self.actual else " "#si es la cancion actual mostramos un asterisco sino un espacio
            print(f"{marca} {indice}. {nodo.dato}")#mostramos el indice y la cancion
            nodo, indice = nodo.sig, indice + 1#actualizamos el nodo y el indice
     #ejecutamos el comando llamando a _ejecutar haciendo un try si no se puede salta error
    def ejecutar(self, linea):
        try:
            self._ejecutar(linea)
        except Exception:
            print("Error: no se pudo ejecutar el comando")

    def _ejecutar(self, linea):
        linea = linea.replace("\ufeff", "").strip()#dejamos la linia limpia evitamos espacios puestos sin querrer para que no de probelemas 
        if not linea:#si no hay linia no hacemos nada
            return
        print(f"> {linea}")#eco del comando que se pide en el enunciado no se debe imprimir en main.py

        comando, _, resto = linea.partition(" ")#separamos el comando de del resto es decir si queremos el AGREGAR 1 separamos agreagar de 1 asi es mas facil trabajar con el comando y el parametro
        #esto nos permite hacerlo .partition que nos debvuelve una tupla con el comando y el resto de la linia
        resto = resto.strip()

        comandos = self._tabla_comandos()#comprobacion para comandos no existentews
        if comando not in comandos:
            print(f"Comando desconocido: {comando}")
            return
        metodo, tipo = comandos[comando]#aqui extraemos lo que antes en la lista de comandos hemosm dicho que era el parametro que espera cada comando

        if tipo == "ninguno":
            if resto:
                print("Error: parámetros no válidos")#si no se espera un parametro y se pone uno debemos de mostrar un error 
                return
            metodo()
        elif comando == "ORDENAR":#ordenadar es un metodo difente ya que comprueba por si mismo si el parametro es valido o ni y da error si es el mismo 
            metodo(resto)
        elif not resto:
            print("Error: falta el argumento")#si necesita argumento y no tiene mostramos un error
        elif tipo == "uno" and len(resto.split()) != 1:
            print("Error: parámetros no válidos")
        else:
            metodo(resto)#si todo es correcto llamamos al metodo
            

        if comando == "ORDENAR":#es un metodo diferente a si que debemos hacerlo asi para evitar el error 
            if (
                len(argumentos) != 2
                or argumentos[0] not in ("titulo", "artista", "duracion")
                or argumentos[1] not in ("INSERCION", "MERGE")
            ):
                print("Error: parámetros de ORDENAR no válidos")
                return

            campo, algoritmo = argumentos#guardamos los parametros en variables
            clave = lambda cancion: getattr(cancion, campo)#guardamos la clave para ordenar por el campo que nos han pasado
            if algoritmo == "INSERCION":#si es insecion la insertamos la cancion en la lista
                self.lista.ordenar_insercion(clave)
            else:#si es merge la ordenamos con merge
                self.lista.ordenar_merge(clave)
            print(f"Lista ordenada por {campo} ({algoritmo})")
            return

        print(f"Comando desconocido: {comando}")#si el comando no esta mostramos un mensaje de error
    
    
