def ordenar_insercion(v, clave):
    for i in range(1, len(v)):
        valor = v[i]
        j = i - 1
        while j >= 0 and clave(v[j]) > clave[valor]:
            v[j + 1] = v[j]
            j -= 1  
        v[j + 1] = valor
        
