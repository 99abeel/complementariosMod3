# Escribe un programa que solicite dos números por teclado y nos diga si son primos gemelos
# o no. Dos números primos son gemelos cuando son primos, y además están separados por
# dos unidades. Por ejemplo, 3 y 5, 11 y 13, etc.

# Función auxiliar para verificar si es primo (simplifica el código principal)
def es_primo(n):
    if n < 2:
        return False
    # Verificamos divisores desde 2 hasta n-1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num1 = int(input("Introduce el primer número: "))
num2 = int(input("Introduce el segundo número: "))

# Condición: Ambos primos Y diferencia absoluta de 2
if es_primo(num1) and es_primo(num2) and abs(num1 - num2) == 2:
    print(f"{num1} y {num2} SON primos gemelos.")
else:
    print(f"{num1} y {num2} NO son primos gemelos.")