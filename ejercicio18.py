# Realiza el control de acceso a una caja fuerte. La combinación será un número de 4 cifras.
# El programa nos pedirá la combinación para abrirla. Si no acertamos, se nos mostrará el
# mensaje “Lo siento, esa no es la combinación” y si acertamos se nos dirá “La caja fuerte se
# ha abierto satisfactoriamente”. Tendremos cuatro oportunidades para abrir la caja fuerte.

CLAVE_REAL = "1234"
intentos = 0
abierta = False

# Bucle: Se ejecuta mientras no excedamos intentos Y la caja siga cerrada
while intentos < 4 and not abierta:
    intento_usuario = input(f"Introduce la combinación (Intento {intentos+1}/4): ")
    
    if intento_usuario == CLAVE_REAL:
        abierta = True
    else:
        print("Lo siento, esa no es la combinación")
        intentos += 1

if abierta:
    print("La caja fuerte se ha abierto satisfactoriamente.")
else:
    print("Has agotado las 4 oportunidades. Caja bloqueada.")