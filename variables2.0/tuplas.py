
#Creando tuplas con función tuple()
tupla = tuple(["dato1", "dato2"]) #Hay que indicarle que al crear la tupla hay que pasarle una lista como parámetro con sus campos. 

#Creando tupla sin función ni paréntesiso
tupla1 = "dato1", "dato2" #Otra forma de crear tuplas, a diferencia del desempaquetado, sería como empaquetar datos en una tupla. Es lo mismo que con los parentésis.
#creando tupla de 1 elemento. 
tupla_de_1_elemento = ("dato1",) #Para crear una tupla de un solo elemento, hay que poner una coma al final, sino lo toma como un string normal.
print(f'Tupla sin función ni paréntesis: {tupla1}')

print(f'Tupla con función tuple(): {tupla}') #Muestra toda la tupla
print(f'Tupla de 1 elemento: {tupla_de_1_elemento}')