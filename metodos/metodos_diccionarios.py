
diccionario = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "New York"
}
claves = diccionario.keys() #Muestra las claves del diccionario. Nos servirá para recorrerlo con bucles
valor_nombre = diccionario.get("nombre2") #Devuelve el valor asociado a la clave "nombre" Lo bueno es que si no encuentra la clave, no da error, devuelve None, indica que no tiene valor, parecido al undefined JS y el programa continúa 
print(diccionario["nombre"])

print(diccionario) #Muestra todo el diccionario
print(valor_nombre) #Muestra el valor asociado a la clave "nombre"
diccionario.pop("nombre") #Elimina el elemento con la clave "nombre", el segundo valor es el valor por defecto que se devuelve si no se encuentra la clave.
print(diccionario) #Muestra todo el diccionario, que ya no tiene el elemento con

diccionario_iterable = diccionario.items() #Nos devuelve una lista de tuplas con los pares clave-valor del diccionario, para poder recorrerlo con bucles
print(diccionario_iterable)

diccionario.clear() #Elimina todos los elementos del diccionario, dejándolo vacío
print(diccionario) #Muestra todo el diccionario, que ahora está vacío