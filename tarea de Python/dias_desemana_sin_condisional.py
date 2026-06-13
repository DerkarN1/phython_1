#fecha: 2024-06-01
#Tema:dias de la semana sin condicionales
# Autor: Bryan Adriano Nazareno Quinonez
# Solicitar el número al usuario
numero = int(input("Ingrese un número entre 1 y 7: "))

# Definir la lista de días (nuestro "arreglo")
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

# Validamos rápidamente que esté en el rango para evitar errores de índice
if 1 <= numero <= 7:
    # Accedemos directamente al elemento usando el índice
    dia_seleccionado = dias[numero - 1]
    print(f"{numero} → {dia_seleccionado}")
else:
    print("Número fuera de rango.")