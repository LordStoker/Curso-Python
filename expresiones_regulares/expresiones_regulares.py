import re

texto = '''Hola maestro, esta es la cadena 12. , como estás mi capitán
Esta es la segunda línea de.123 texto
Y esta es la. final definitiva. mi capitán1'''

#Búsqueda simple
# resultado = re.search("Hola", texto)



#\d -busca dígitos numéricos del 0 al 9

# resultado = re.findall(r"\d", texto)
# print(resultado)

#\D -busca cualquier carácter que no sea un dígito

# resultado = re.findall(r"\D", texto)
# print(resultado)

# #\w busca carácteres alfanuméricos [a-z A-Z 0-9 _]
# resultado = re.findall(r"\w", texto)
# print(resultado)

#\W busca TODO MENOS carácteres alfanuméricos [a-z A-Z 0-9 _]
# resultado = re.findall(r"\W", texto)
# print(resultado)

#\s busca espacios en blanco (espacios, tabulaciones, saltos de línea)
# resultado = re.findall(r"\s", texto)
# print(resultado)

#\S busca TODO MENOS espacios en blanco (espacios, tabulaciones, saltos de línea)
# resultado = re.findall(r"\S", texto)
# print(resultado)

# . busca TODO MENOS saltos en línea
# resultado = re.findall(r".", texto)
# print(resultado)

#\n busca  saltos en línea
# resultado = re.findall(r"\n", texto)
# print(resultado)

#\ cancelar caracteres especiales, cancelando la función del punto y buscando puntos. 
# resultado = re.findall(r"\.", texto)
# print(resultado)

#Re que busque en una cadena un número, seguido de un punto y un espacio
# resultado = re.findall(r"\d\.\s", texto)
# print(resultado)

#Busca el principio de la línea, no se utiliza solo, sino con alguna otra combinación o expresión
# resultado = re.findall(r"\^Esta", texto, flags=re.M) #flags=re.M hace que el ^ y $ funcionen al inicio y final de cada línea, en vez de tomar como 1 línea todo el texto. 
# print(resultado)

#$ Busca el final de la línea, no se utiliza solo, sino con alguna otra combinación o expresión
# resultado = re.findall(r"capitán$", texto, flags=re.M) 
# print(resultado)

#{n} - busca exactamente n repeticiones de un patrón
# resultado = re.findall(r"\d{2}", texto) #Busca exactamente 2 dígitos numéricos seguidos.
# print(resultado)

#{n,m} al menos n y como máximo m repeticiones de un patrón
# resultado = re.findall(r"\d{2,3}", texto) Busca entre 1 y 3 dígitos numéricos seguidos.
# print(resultado)

# | busca una cosa o la otra
resultado = re.findall(r'\d{2,4}|capitán', texto) #Busca entre 2 y 4 dígitos numéricos seguidos o la palabra capitán.
print(resultado)