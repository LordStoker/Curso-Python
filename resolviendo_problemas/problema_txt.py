
#2 listas, 1 con nombre, otra con apellidos. 

nombres = ["Lucas", "Matías", "Camila", "Pedro", "Roberto"]
apellidos = ["González", "Rodríguez", "López", "Pérez", "Martínez"]

with open("resolviendo_problemas\\nombres_y_apellidos.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Nombres Apellidos\n_____________\n\n") #Escribimos el encabezado del archivo.
    for n, a in zip (nombres, apellidos):
        archivo.write(f"{n} {a}\n ------------\n")
    