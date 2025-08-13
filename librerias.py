#import math

#raiz = math.sqrt(9)
#print(raiz)

# Ingresar un número
numero = float(input("Ingresa un número positivo: "))

# Verificamos si es positivo
if numero >= 0:
    raiz = numero ** 0.5  # Usamos potencia: elevar a 1/2 es lo mismo que raíz cuadrada
    print(f"La raíz cuadrada de {numero} es: {raiz}")
else:
    print("Error: el número debe ser positivo.")
