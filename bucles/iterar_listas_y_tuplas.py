#Este código funciona tanto para recorrer tuplas como listas como sets a excepción de la función len().
animales = list({"gato", "perro", "loro", "cocodrilo"})
numeros = {52,16,14,72}
print(animales)

# Recorriendo la lista animales
for animal in animales:
    print(f'Ahora sale el {animal}')
    
#Recorriendo la lista números y multiplicando x 10
for numero in numeros:
    resultado = numero * 10
    print(f'El resultado de {numero} es {resultado}')
    
    
#Para poder iterar 2 listas a la vez usamos la función zip(). Ambas listas deben tener la misma cantidad de elementos.
for numero, animal in zip(numeros, animales):
    print(f'Recorriendo lista 1: {numero}')
    print(f'Recorriendo lista 2: {animal}')
    
#Forma no óptimo de recorrer una lista
# Iteración con la función range(), el primer parámetro es el inicio, el segundo el fin (no se incluye) y el tercero es el paso. Si tiene 1 sólo parámetro será desde 0 hasta N.
for num in range(len(numeros)):#No funciona para sets porque no tienen índice
    print(f'Número: {num}')

#Forma correcta de reccorer lista con su índce. 
for num in enumerate(numeros):
    indice, valor = num
    print(f'Índice: {indice}, Valor: {valor}')
    
#Usando el else
for numero in numeros:
    print(f'Número: {numero}')
else:
    print('Hemos terminado de recorrer la lista') #El else siempre se recorre en un for 1 vez al final, aunque la lista esté vacía. 
    
    print(type(animales))
    print(type(numeros))