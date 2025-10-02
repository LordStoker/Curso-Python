
ingreso_mensual = 1200000
gasto_mensual = 9000000

if ingreso_mensual > 100000:
    if ingreso_mensual - gasto_mensual > 2000:
        print("Eres una persona de ingresos altos.")
    elif ingreso_mensual - gasto_mensual < 0:
        print("Ojo, que estás en deficit. Revisa tus gastos.")
        
elif ingreso_mensual > 10000:
    print("Eres una persona de dineritos frescos.")
    
else:
    print("Eres pobre, rata inmunda.")
    