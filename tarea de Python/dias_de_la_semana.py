#fecha: 2024-06-01
#Tema:dias de la semana
# Autor: Bryan Adriano Nazareno Quinonez

# Solicitar el número al usuario y convertirlo a entero
numero = int(input("Ingrese un número entre 1 y 7: "))

# Evaluar el número usando condicionales
if numero == 1:
    print("1 → Lunes")
elif numero == 2:
    print("2 → Martes")
elif numero == 3:
    print("3 → Miércoles")
elif numero == 4:
    print("4 → Jueves")
elif numero == 5:
    print("5 → Viernes")
elif numero == 6:
    print("6 → Sábado")
elif numero == 7:
    print("7 → Domingo")
else:
    print("Número fuera de rango. Debe ser entre 1 y 7.")