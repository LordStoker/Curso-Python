#creando las listas
frutas = ["banana", "manzana", "ciruela", "pera", "naranja", "granada", "durazno"]
cadena_letra = "Hola mundo"
numeros = [1,2,3,4,5,6,7,8,9,10]

#Evitamos el print de granada con un continue.
for fruta in frutas:
    if fruta == "granada":
        continue #Salta todas las instrucciones posteriores y pasa a la siguiente iteración sin ejecutar el bloque de ese bucle.
    print(f'Me voy a comer una {fruta}')
    
for fruta in frutas:
    print(f'Me voy a comer una {fruta}')
    if fruta == "pera":
        break #Termina el bucle y no se ejecuta ninguna instrucción posterior.
else:
    print('Hemos terminado de recorrer la lista') #Al haber un break, el else tampoco se ejecutará. 
    
for letra in cadena_letra:
    print(f'Letra: {letra}') 
    
#for en una sola línea de código
numeros_duplicados = [numero * 2 for numero in numeros] #multiplicamos el valor de número x 2 en cada iteración y se crea una lista con el valor de cada uno.
print(numeros_duplicados)