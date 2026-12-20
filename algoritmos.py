def ordenar_insercion_array(v, clave):    #ordena la lista v por inserción, sin crear otra lista
    for i in range(1, len(v)):    #empiezo en 1 porque un solo elemento ya está ordenado
        valor = v[i]
        j = i - 1   #comparar con el que tiene a su izquierda
        while j >= 0 and clave(v[j]) > clave(valor):     # mientras no me salga de la lista y el de la izquierda sea mayor
            v[j + 1] = v[j] #el mayor una posición a la derecha
            j -= 1  #siguiente de la izquierda
        v[j + 1] = valor #elemento en el hueco que ha quedado

def busqueda_secuencial(v,id):  #busca una canción por su id mirando de una en una
    for cancion in v:  #recorro todas las canciones del catálogo
        if cancion.id == id:    #si el id coincide, encontrada
            return cancion
        return None

# para mantener compatibilidad con los archivos que usan el nombre antiguo.
busqueda_sequencial = busqueda_secuencial

def busqueda_binaria_iter(v, id): #búsqueda binaria iterativa (v tiene que estar ordenado por id)
    inicio = 0
    fin = len(v) - 1
    while inicio <= fin: 
        medio = (inicio + fin) // 2 #posición del elemento de en medio   
        if v[medio].id == id:    #si es el de en medio, encontrado
            return v[medio]
        if v[medio].id < id:  #si el de en medio es menor, sigo por la mitad derecha
            inicio = medio + 1
        else:   #si es mayor, sigo por la mitad izquierda
            fin = medio - 1
        return None

def busqueda_binaria_rec(v, id, inicio, fin):   #búsqueda binaria recursiva (empieza con inicio = 0 y fin = len(v) - 1)
    if inicio > fin:    #no quedan elementos, no está
        return None
    medio = (inicio + fin) // 2 #posición del elemento de en medio
    if v[medio].id == id:   #si es el de en medio, encontrado
        return v[medio]
    if v[medio].id < id:    #busco en la mitad derecha
        return busqueda_binaria_rec(v, id, medio + 1, fin)
    return busqueda_binaria_rec(v, id, inicio, medio - 1)   #busco en la mitad izquierda