"""x = 3
y = 2
z = 1
suma = x + y + z
print ("la suma es:", suma)

x = 5
y = 7
z = 1
suma = x + y + z
print ("la suma es:", suma)

x = 1
y = 7
z = 1
suma = x + y + z
print ("la suma es:", suma)"""

"""def suma(x,y,z):
    resultado = x+y+z
    print (resultado)

suma (1,4,5)
suma(3,6,7)
suma(4,5,6)"""

valores = [4,5,6,7,8]
def suma(valores):
    resultado = sum(valores)
    return resultado

resultado = suma(valores)
print (resultado)