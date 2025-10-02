
#falto el profesor y crean la clase. 

#pedimos nombre y edad de compañeros. 

#función para obtener al asistente y al profesor según la edad. 
def obtener_compañeros(cantidad_de_compañeros):
    #creando la lista con los compañeros.
    compañeros = []
    
    #ejecutando un for para pedir información de cada compañero.
    for i in range(cantidad_de_compañeros):
        nombre = input("Ingrese el nombre del compañero: ")
        edad = int(input("Ingrese la edad del compañero: "))
        compañero = (nombre, edad)
        
        #agregamos la información a la lista
        compañeros.append(compañero)
        
    #ordenamos la lista por edad usando lambda
    compañeros.sort(key=lambda compañero_edad: compañero_edad[1])  # Ordenar por edad (segundo elemento de la tupla)
    #compañeros[x] devuelve una tupla con (nombre, edad) y después accedemos al nombre
    #para definir al asistente y al profesor.
    asistente = compañeros[0]  # El más joven
    profesor = compañeros[-1]  # El mayor
    
    #devolvemos una tupla
    return asistente, profesor

#desempaquetamos lo que nos devuelve la función en dos variables.
asistente, profesor = obtener_compañeros(3)

print(f"El asistente es: {asistente[0]}")
print(f"El profesor es: {profesor[0]}")
    

