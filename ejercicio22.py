# Observa atentamente el siguiente algoritmo e indica los errores que presenta. Corrígelo
# para que se ejecute correctamente.
# Algoritmo Mod3_Ej22
# Definir numIntentos Como Entero
# Definir valorIntroducido Como Caracter
# Definir MAX_INTENTOS Como Entero
# //Inicialización de la variable numIntentos
# numIntentos<-1
# //Inicialización de la variable MAX_INTENTOS, la cual trataremos como si fuera una
# //CONSTANTE
# MAX_INTENTOS<-5
# Escribir "¿Cuál es la capital de Francia?"
# Leer valorIntroducido
# Mientras valorIntroducido<>"París" o MAX_INTENTOS-numIntentos<>0 Hacer
# Escribir "Respuesta incorrecta"
# Escribir "Sólo quedan ", MAX_INTENTOS-numIntentos, " intentos"
# Escribir "¿Cuál es la capital de Francia?"
# Leer valorIntroducido
# Fin Mientras
# Si MAX_INTENTOS-numIntentos<>0 Entonces
# Escribir "Bravo"
# SiNo
# Escribir "Revise sus conocimientos de geografía"
# FinSi
# FinAlgoritmo
# -------------------------------------------------------------------

#El algoritmo original tiene tres errores graves:

#Condición del Mientras: Usa un O lógico (or). Si no aciertas la palabra (True), 
# el bucle sigue aunque se acaben los intentos. Debe ser un Y lógico (and). Queremos que repita mientras: (No sea "París") Y (Queden intentos).

# Contador: No incrementa la variable numIntentos dentro del bucle, creando un bucle infinito.

# Mensajes: La lógica para decir "Bravo" o "Revise" estaba ligeramente invertida o confusa al depender de la resta.

#Código Corregido en Python:

numIntentos = 1
valorIntroducido = "" # Inicializamos vacío para entrar a la lógica
MAX_INTENTOS = 5

print("¿Cuál es la capital de Francia?")
valorIntroducido = input()

# Corregimos la condición: Mientras NO sea París Y queden intentos
while valorIntroducido != "París" and numIntentos < MAX_INTENTOS:
    print("Respuesta incorrecta")
    print(f"Sólo quedan {MAX_INTENTOS - numIntentos} intentos")
    
    # Error corregido: Hay que incrementar el contador
    numIntentos += 1
    
    print("¿Cuál es la capital de Francia?")
    valorIntroducido = input()

# Comprobamos por qué salió del bucle
if valorIntroducido == "París":
    print("Bravo")
else:
    print("Revise sus conocimientos de geografía")