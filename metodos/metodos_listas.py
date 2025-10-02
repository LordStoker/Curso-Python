
lista = list(["manzana", "banana", "cereza"]) #Otra forma de definir una lista, usando la función list()

lista.append("naranja") #Agrega un elemento al final de la lista

lista.insert(2, "Añadido con índice") #Añade un elemento en la posición indicada, corriendo los demás elementos a la derecha

lista.extend(["kiwi", "sandía"]) #Agrega varios elementos al final de la lista
print(lista)
lista.pop() #Elimina el último elemento de la lista si no le pasamos el índice. Si le pasamos el índice, elimina el elemento en esa posición. Con -1 podemos borrar el último elemento, -2 el penúltimo, etc.
lista.remove("banana") #Elimina la primera aparición del elemento que le pasamos como parámetro. Si no lo encuentra, da error.

lista.sort() #Ordena los elementos de la lista en orden alfabético o numérico. Si hay elementos de distintos tipos, da error. Con reverse=True como parámetro, ordena en orden inverso.

lista.reverse() #Invierte el orden de los elementos en la lista, que no es lo mismo que ordenarlos en orden inverso.
print(lista)
cantidad_elementos = len(lista) #Devuelve la cantidad de elementos en la lista

print(cantidad_elementos)

lista.clear() #Elimina todos los elementos de la lista, dejándola vacía
