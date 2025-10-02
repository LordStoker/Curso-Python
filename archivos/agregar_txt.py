with open("archivos\\texto.txt", "a", encoding="utf-8") as archivo: #Agregar texto al fichero existente.  

    archivo.write("\n") #Salto de línea para que no se pegue al final del texto existente.
    for i in range(5): archivo.write(f"- Esta es la línea {i+1} \n")
    # archivo.write("Hola, este es un nuevo archivo de texto.\n")
    # archivo.write("Estamos escribiendo en él usando Python.\n")
    # archivo.write("¡Es muy sencillo!\n")
    #Escribiendo 2 líneas
    # archivo.writelines(["Hola k tal?\n", "Patata\n"])
    #Escribiedo 2 líneas más
    # archivo.writelines(["Hola k tal?\n", "Patata\n"])