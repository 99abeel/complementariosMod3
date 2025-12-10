# Muestra los números del 320 al 160, contando de 20 en 20 hacia atrás utilizando los tres
# bucles, al igual que el ejercicio anterior.

print("--- Versión con FOR ---")
# El -20 indica que restamos. El 159 es para que incluya el 160.
for i in range(320, 159, -20):
    print(i, end=" ")
print()

print("\n--- Versión con WHILE ---")
num = 320
while num >= 160:
    print(num, end=" ")
    num -= 20
print()