
datos_en_tupla = ("Lucas", "Dalto", 32)
datos_en_lista = ["Lucas", "Dalto", 32]
datos_en_set = {"Lucas", "Dalto", 32}

nombre, apellido, edad = datos_en_set # Desempaquetado de variables, asignamos valores a variables según el orden en que están en la lista
#Funciona tanto con listas como con tuplas y sets sólo que al no tener un orden los sets, las variables pueden quedar desordenadas

print(f"Nombre: {nombre}")
print(f"Apellido: {apellido}")
print(f"Edad: {edad}")