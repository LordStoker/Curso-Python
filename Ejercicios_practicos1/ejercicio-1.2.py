
# Calcular tiempo de texto que se tardar en leer una frase (Ejercicio A)

frase = input("Escriba una frase para calcular el tiempo que tardaría en leerla: ")
palabras_separadas = frase.split(" ")
num_palabras = len(palabras_separadas)
# print(f'Dijiste {num_palabras} palabras y tardarías {num_palabras/2} segundos en leerla.')
tiempo_en_leer_text = num_palabras / 2

if tiempo_en_leer_text <= 60: #Ejercicio B
    print(f'Dijiste {num_palabras} palabras y tardarías {num_palabras/2} segundos en leerla.')
    
else:
    print(f'Valiste verga, tampoco me escribas aquí un testamento')
    
print(f'Dalto diría esta frase en {num_palabras *100 // 2/1.3 / 100 } segundos.')