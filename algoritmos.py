def ordenar_insercion(v, clave):    #ordena la lista v por inserción, sin crear otra lista
    for i in range(1, len(v)):    #empiezo en 1 porque un solo elemento ya está ordenado
        valor = v[i]
        j = i - 1   #comparar con el que tiene a su izquierda
        while j >= 0 and clave(v[j]) > clave(valor):     # mientras no me salga de la lista y el de la izquierda sea mayor
            v[j + 1] = v[j] #el mayor una posición a la derecha
            j -= 1  #siguiente de la izquierda
        v[j + 1] = valor #elemento en el hueco que ha quedado

def busqueda_sequencial(v,id):  #busca una canción por su id mirando de una en una
        for cancion in v:  #recorro todas las canciones del catálogo
        if cancion.id == id:    #si el id coincide, encontrada
            return cancion
    return None

def busqueda_binaria(v, id): 
     inicio = 0
     fin = len(v) - 1
        while inicio <= fin: 
            medio = (inicio + fin) // 2   
            if v[medio].id == id:    
                return v[medio]
            if v[medio].id < id:  
                inicio = medio + 1
            else:   
                fin = medio - 1
        return None
     