contraseña_almacenada = "mi_contraseña_secreta"
contraseña_escrita = input("Escribe la contraseña: ")

if contraseña_almacenada == contraseña_escrita:
    print("Iniciando sesión...")
    print("Forma parte del if")
else:
    print("Contraseña incorrecta.")
    print("Forma parte del else")
print("Fin del programa. Fuera del if-else")
