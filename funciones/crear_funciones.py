#Función sin parámetros y sin retorno
# def saludar():
#     print("Hola, bienvenido a Python")
    
# saludar()
# saludar()
# saludar()
# saludar()
# saludar()

#Función con parámetros y sin retorno
def saludar(nombre, sexo):
    sexo = sexo.lower()
    if sexo == "mujer":
        adjetivo = "mi reina"
        print(f'Hola {nombre}, {adjetivo} bienvenida a Python')
    elif sexo == "hombre":
        adjetivo = "mi rey"
        print(f'Hola {nombre}, {adjetivo} bienvenido a Python')
    else:
        adjetivo = "indefinido/binario/binarie/transfluido"
        print(f'Hola {nombre}, {adjetivo} bienvenide a Python')

saludar("Tomas", "hoMBrE")
saludar("Ana", "MUjeR")
saludar("Luis", "a")

#función que devuelve valores en vez de imprimirlos por pantalla, esto nos permite almacenar el valor que nos devuelve la función y trabajar con ese valor. 
def crear_contraseña_random(num):
    chars = 'abcdefghij'
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num-2
    c2 = num
    c3 = num-5
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{num*2}"
    num * 2
    return( contraseña, num ) #Se puede devolver una tupla sin los paréntesis return contraseña, num
    
crear_contraseña_random(545646)
contraseña_creada, num = crear_contraseña_random(545646) #Desempaquetado de tupla.
print(f'Tu contraseña es {contraseña_creada} y el número es {num}')


