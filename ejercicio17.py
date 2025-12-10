# Muestra la tabla de multiplicar de un número introducido por teclado.

numero = int(input("Introduce un número para ver su tabla: "))

print(f"Tabla del {numero}:")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")