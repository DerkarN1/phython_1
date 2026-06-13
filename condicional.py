#fecha: 2024-06-01
#Tema:Primer programa en Python
# Autor: Bryan Adriano Nazareno Quinonez

edad = 22
es_soltero = True
nombre = "Jose de la Cuadra"
print(f"hola {nombre}")
if es_soltero:
    print("Te esperamos en la fiesta de inicio del mundial")
    print("en el lugar de siempre")
else:
    print("Debes querarte en casa")

if(edad >= 18 and es_soltero==False):
    print("nos quedaremos hasta el otro dia")
else:
    print("debes quedarte en casa")