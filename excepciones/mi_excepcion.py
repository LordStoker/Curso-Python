#creando mi propia excepción personalizada
class MiExcepcion(Exception):
    def __init__(self,err):
        print(f"Impresionante, comestiste el siguiente error: {err}")
      

#Lanzando mi propia Excepción
try:
    raise MiExcepcion("Esto es un error personalizado")
except:
    print("Manejando la excepción personalizada")