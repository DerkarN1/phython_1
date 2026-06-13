#fecha: 2024-06-01
#Tema:tabla de multiplicar
# Autor: Bryan Adriano Nazareno Quinonez

# Solicitar el número de la tabla
tabla = int(input("Ingrese un número entre 1 y 30 para la tabla de multiplicar: "))

# Validar que esté en el rango solicitado
if 1 <= tabla <= 30:
    print(f"\n--- Tabla del {tabla} ---")
    # El ciclo va desde 1 hasta 12
    for i in range(1, 13):
        resultado = tabla * i
        # Usamos f-strings para formatear el texto limpiamente
        print(f"{tabla} × {i} = {resultado}")
else:
    print("Por favor, ingrese un número válido entre 1 y 30.")