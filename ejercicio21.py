# Escribe un programa que permita ir introduciendo una serie indeterminada de números
# mientras su suma no supere el valor 10000. Cuando esto último ocurra, se debe mostrar el
# total acumulado, el contador de los números introducidos y la media.

suma_total = 0
contador = 0

print("Ve introduciendo números. El programa parará si la suma supera 10000.")

while suma_total <= 10000:
    numero = float(input("Introduce número: "))
    suma_total += numero
    contador += 1

# Al salir del bucle, mostramos resultados
media = suma_total / contador
print("--- Límite superado ---")
print(f"Total acumulado: {suma_total}")
print(f"Números introducidos: {contador}")
print(f"Media: {media:.2f}")