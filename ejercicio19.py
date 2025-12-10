# Escribe un programa que calcule la media de un conjunto de números positivos introducidos
# por teclado. A priori, el programa no sabe cuántos números se introducirán. El usuario
# indicá que ha terminado de introducir los datos cuando meta un número negativo.

suma = 0
contador = 0

print("Introduce números positivos. Introduce un negativo para terminar.")
# Lectura anticipada (fuera del bucle)
numero = float(input("Introduce un número: "))

while numero >= 0:
    suma += numero
    contador += 1
    # Lectura siguiente (al final del bucle)
    numero = float(input("Introduce otro número: "))

if contador > 0:
    media = suma / contador
    print(f"Has introducido {contador} números positivos.")
    print(f"La media es: {media:.2f}")
else:
    print("No has introducido ningún número positivo.")