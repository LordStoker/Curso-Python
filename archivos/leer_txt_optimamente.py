
#abriendo el archivo con with open
with open("archivos\\texto.txt", encoding="utf-8") as archivo: #Si se abre el archivo se ejecuta el código del bloque. 
    #leemos el archivo
    contenido = archivo.read()
    print(contenido)
#No es necesario cerrar el archivo, se cierra automáticamente al salir del bloque with.
    