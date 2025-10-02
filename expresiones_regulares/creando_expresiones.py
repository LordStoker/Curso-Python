import re
texto = "Hola, Tomás, mi número es: +34 603 2147-9874"

pattern = r'\+\d{2}\s\d{3}\s\d{4}\W\d{4}'

resultado = re.sub(pattern, "Número oculto",texto)
print(resultado)