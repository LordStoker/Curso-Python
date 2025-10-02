
#Listas (tipo de matriz) modificables (usa [])
lista = ["manzana", "banana", "cereza", True, 5, 3.14]
#tuplas inmutable(no se pueden modificar) (usa ())
tupla = ("manzana", "banana", "cereza", True, 5, 3.14)

#Conjunto set (no permite duplicados, no tiene orden con {}) Se puede redefinir y reconstuir, pero al igual que la tupla no permite modificar un elemento en una posición específica
conjunto = {"manzana", "banana", "cereza", True, 5, 3.14, "manzana"} #Elimina el duplicado, no lo muestra en el print.

#diccionario (viene a ser como un json en JS) (usa {}) Se accede a los valores por el nombre asociado, a diferencia de las demás que va por el índice automático del dato compuesto. 
diccionario = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "New York"
}

print(lista[1]) #Devolverá banana. Es un array indexado, empieza en 0
print(tupla[1]) #Devolverá banana. Es un array indexado, empieza en 0

lista[3] = False #Modifica el valor en la posición 3
print(lista) #Devolverá ['manzana', 'banana', 'cereza', False, 5, 3.14]

#tupla[3] = False #Error. No se puede modificar una tupla

#conjunto[3] = False #Error. No se puede modificar un set

print(tupla) #Devolverá ('manzana', 'banana', 'cereza', True, 5, 3.14)

#print(conjunto[1]) #Error. No se puede acceder a un set por índice, se corren mediante bucles. 
print (conjunto) #Devolverá el conjunto en un orden aleatorio, no necesariamente el mismo cada vez que se imprime

print(diccionario["nombre"]) #Devolverá Juan. Se accede mediante la clave.




