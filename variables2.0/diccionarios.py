
#Creando un diccionario con dict()
dict_diccionario = dict(nombre="Lucas", apellido="Dalto", edad=32) #Estructura clave: valor
print(dict_diccionario)

#las listas no pueden ser keys, por lo que usamos tuplas o bien frozenset

diccionario = { frozenset(["nombre", "apellido"]) : "Lucas Dalto", ("edad",) : 32} #Estructura clave: valor
diccionario_key_tupla = {('nombre', 'apellido'): "Lucas Dalto", ('edad',): 32} #Estructura clave: valor

#Creando diccionarios con fromkeys() -- Nos permite crear un diccionario con valores vacíos. 
diccionario_fromkeys = dict.fromkeys(["nombre", "apellido", "edad"]) #El primer dato es un iterable y el segundo el valor, por eso se lo pasamos como lista, para que cada elemento sea una key, sino, lo que nos recorre es el carácter de cada string.

print(diccionario)
print(diccionario_key_tupla)
print(diccionario_fromkeys)