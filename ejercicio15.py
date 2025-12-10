# Muestra los números múltiplos de 5 de 0 a 100 realizando tres versiones del ejercicio, una
# con un bucle for, otra con un whileprint("--- Versión con FOR ---")

# range(inicio, fin, paso)
for i in range(0, 101, 5):
    print(i, end=" ")
print() # Salto de línea

print("\n--- Versión con WHILE ---")
num = 0
while num <= 100:
    print(num, end=" ")
    num += 5
print()