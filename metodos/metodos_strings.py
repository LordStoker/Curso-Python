cadena1 = 'Hola, buenas, tardes'
cadena2 = "Máquina, titán, fiera, crack, master"

resultado = dir(cadena1)  # Función que muestra todos los métodos disponibles para el tipo de dato string

#Modificación de strings
resultado1 = cadena1.upper() # Convierte todo el string a mayúsculas
resultado2 = cadena1.lower() # Convierte todo el string a minúsculas#
resultado3 = cadena1.capitalize() # Convierte la primera letra del string a mayúscula y el resto a minúscula


#Buscar dentro de un string
resultado4 = cadena1.find("a") # Busca la posición inicial de la subcadena "a" en cadena1. Devuelve -1 si no la encuentra
resultado5 = cadena1.index("a") # Busca la posición inicial de la subcadena "a" en cadena1. Devuelve un error si no la encuentra

#Consulta sobre un string
resultado6 = cadena1.isnumeric() # Devuelve True si todos los caracteres en el string son numéricos
resultado7 = cadena1.isalpha() # Devuelve True si todos los caracteres en el string son alfanuméricos, los espacios y signos de puntuación hacen que devuelva False
resultado8 = cadena1.count("a") # Devuelve la cantidad de veces que aparece la subcadena "a" en cadena1, si no aparece devuelve 0 
resultado9 = len(cadena1) # Devuelve la cantidad de caracteres que tiene el string, incluyendo espacios y signos de puntuación (Es una función, no un método propio de strings)
resultado10 = cadena1.startswith("H") # Devuelve True si el string empieza con el carácter o subcadena indicada
resultado11 = cadena1.endswith("rdees") # Devuelve True si el string termina con el carácter o subcadena indicada

resultado12 = cadena1.replace("buenas", "buenísimas") # Reemplaza la subcadena valor1 por valor2 en cadena1. Crea una copia con el replace, no modifica el elemento original. Si no la encuentra, devuelve el string original
resultado13 = cadena2.split(", ") #Nos devuelve una lista separando los elementos con el separador que le pasemos, en este caso por comas. 

print(resultado)
print(resultado1)
print(resultado2)
print(resultado3)
print(resultado4)
print(resultado5)
print(resultado6)
print(resultado7)
print(resultado8)
print(resultado9)
print(resultado10)
print(resultado11)
print(resultado12)
print(resultado13[1])