#Definición de variables
a = 5
b = 10
b += 1
c = a + b
#Declaración de variables con camelCase
nombreNumericoAImplementarFormat = 5
#Declaración de variables con snake_case(recomendado en Python)
nombre_del_usuario_registrado = "Juan"
# F-String -> Permite concatenar variables dentro de un string. Se pone el f delante y las variables entre {}, cualquiera sea su tipo de dato
saludo = f"Buenas tardes, {nombreNumericoAImplementarFormat}, {nombre_del_usuario_registrado}"
#Concatenar con +
saludo2 = "Buenas tardes, " + str(nombreNumericoAImplementarFormat) + ", " + nombre_del_usuario_registrado
del nombreNumericoAImplementarFormat  # Elimina la variable nombre
print(saludo)
print(saludo2)
print(c)

# Operadores de pertenencia (in, not in)
print('Bue' in saludo) # Devuelve True porque está la palabra Bue en saludo
print('hola' in saludo) # Devuelve False porque no está la palabra hola en saludo
print('tardes' not in saludo) # Devuelve False porque está la palabra tardes en saludo
print('hola' not in saludo) # Devuelve True porque no está la palabra hola en saludo es case sensitive
print('Juan' in saludo) # Devuelve True porque está la palabra Juan en saludo es case sensitive