#craecion y acceso basico

lista_frutas=["manzana", "platano", "cereza"]


print(lista_frutas[2])


#agregar y eliminar elementos

lista_numeros = [10, 20, 30]
print(lista_numeros)
lista_numeros = [5] + lista_numeros
print(lista_numeros)
lista_numeros.append(40)
print(lista_numeros)


#operaciones matematicas em listas

lista_precios = [100, 200, 300]
lista_precios[0] = lista_precios[0]*2
print(lista_precios)