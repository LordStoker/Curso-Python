with open("archivos\\texto.txt", "w", encoding="utf-8") as archivo: #Si no encontrase el archivo, lo crea. Sobreescribe el archivo, no guarda lo que hubiera antes. 
    #Sobreescribe el archivo
    # archivo.write("Hola, este es un nuevo archivo de texto.\n")
    # archivo.write("Estamos escribiendo en él usando Python.\n")
    # archivo.write("¡Es muy sencillo!\n")
    #Escribiendo 2 líneas
    archivo.writelines(["Hola k tal?\n", "Patata"])
    #Escribiedo 2 líneas más
    archivo.writelines(["Hola k tal?\n", "Patata"])