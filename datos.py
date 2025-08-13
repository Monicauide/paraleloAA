"""a = 10
#print (a)
print(id(a))"""


"""# Declaración de variables
edad = 25                # int
estatura = 1.75          # float
nombre = "Ana"           # str
es_estudiante = True     # bool"""

# Mostrar tipo, valor e identificador (id de memoria)
"""print("Edad:")
print("  Tipo:", type(edad))
print("  Valor:", edad)
print("  ID:", id(edad))"""

"""print("\nEstatura:")
print("  Tipo:", type(estatura))
print("  Valor:", estatura)
print("  ID:", id(estatura))"""

"""print("Nombre:")
print("  Tipo:", type(nombre))
print("  Valor:", nombre)
print("  ID:", id(nombre))"""

"""print("¿Es estudiante?")
print("  Tipo:", type(es_estudiante))
print("  Valor:", es_estudiante)
print("  ID:", id(es_estudiante))"""

#Enteros
"""x = 10
y = -8
z = 99
print (x,y,z)"""

#nombre = input("¿Cuál es tu nombre? ")
#print("Hola,", nombre)

# Solicitar datos al usuario
#nombre = input("¿Cuál es tu nombre? ")
#edad = input("¿Cuántos años tienes? ")

# Mostrar el mensaje
#print("Mi nombre es", nombre, "y tengo", edad, "años.")

#nombre = "Bienvenidos a la UIDE"
#print (nombre)

#x = "5"
#print (x)

"""numero1 = int(input("Ingresa el primer número: "))
numero2 = int(input("Ingresa el segundo número: "))

# Realizar la suma
suma = numero1 + numero2
print(suma)"""


"""# Solicitar datos al usuario
base = float(input("Ingresa la base del rectángulo: "))
print("debes ingresar numeros")
altura = float(input("Ingresa la altura del rectángulo: "))

# Calcular el área
area = base * altura

# Mostrar el resultado
print("El área del rectángulo es:", area)"""



"""try:
    base = float(input("Ingresa la base del rectángulo: "))
    altura = float(input("Ingresa la altura del rectángulo: "))

    area = base * altura
    print("El área del rectángulo es:", area)

except ValueError:
    print("⚠️ Error: Por favor ingresa solo números, no letras.")"""




edad_texto = input("¿Cuál es tu edad? ")  # Esto es de tipo str

# Conversión de str a int
edad_entero = edad_texto

# Operación matemática
edad_en_5 = edad_entero + 5

# Mostrar el resultado convertido a str para concatenar
print("En 5 años tendrás " + str(edad_en_5) + " años.")

