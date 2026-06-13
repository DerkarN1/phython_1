#fecha: 2024-06-01
#Tema:edad de las personas
# Autor: Bryan Adriano Nazareno Quinonez

# Solicitar la edad
edad = int(input("Ingrese la edad de la persona: "))

# Determinar el grupo
if edad < 12:
    print("Grupo: Niño")
elif edad <= 17:  # Si llegó aquí, automáticamente ya sabemos que es mayor o igual a 12
    print("Grupo: Adolescente")
elif edad <= 64:  # Si llegó aquí, sabemos que tiene entre 18 y 64
    print("Grupo: Adulto")
else:             # Si es 65 o más
    print("Grupo: Adulto mayor")