

numeros = [5, 8, 2, 1, 4, 10, 3]

# encontrando el número mayor de un objeto iterable
numero_mas_alto = max(numeros)
print(f'El número más alto es: {numero_mas_alto}')

# encontrando el número menor de un objeto iterable
numero_mas_bajo = min(numeros)
print(f'El número más bajo es: {numero_mas_bajo}')

#Redondeando a 6 decimales
numero = round(3.141592653589793, 6) #El segundo parámetro indica cuántos decimales queremos mostrar. 
print(numero)

#Devuelvo False si el valor es 0, vacío o None. Devuelve True para cualquier otro valor.
resultado_bool = bool(None)
print(resultado_bool)

#Devuelve True si todos los elementos de un iterable son True 
resultado_all = all([1, 2, 3, 4, 'patata', True]) #Devuelve True porque todos los valores son True
print(resultado_all)

#suma todos los valores de un iterable
resultado_sum = sum(numeros)
print(f'La suma de todos los números es: {resultado_sum}')