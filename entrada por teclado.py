#fecha: 2024-06-01
#Tema:Primer programa en Python
# Autor: Bryan Adriano Nazareno Quinonez

edad = 0
nombre = ""

nombre = input("ingresa tu nombre completo: ")
edad = int(input("ingresa tu edad: "))
# int: convierte "22" en 22. convetir una cadena de caracteres en un valor 
# str: convierte 22 en "22" 
print(f"saludos{nombre}, tu edad es {edad}")

if (edad) >= 18:
    print("Puedes sufragar")
else:
    print("No puedes sufragar")
    