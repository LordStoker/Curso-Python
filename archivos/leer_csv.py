import csv

with open("archivos\\datos.csv", encoding="utf-8") as archivo:
    # Leer el contenido del archivo CSV
    contenido = csv.reader(archivo)
    for row in contenido:
        print(row)