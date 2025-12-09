# El programa debe mostrar un menú con una lista de películas y una opción para salir. Si el
# usuario elige una de las películas, el programa mostrará una cita de esa película. Luego se
# debe mostrar nuevamente el menú para que el usuario elija otra película o decida salir.
# Ejemplo de ejecución:
# Elija una opción:
# 1. Una cita de Forrest Gump.
# 2. Una cita de James Bond.
# 3. Una cita de Star Wars.
# 4. Una cita de El Sexto Sentido.
# 5. Una cita de El Padrino
# 6. Salir de la aplicación.
# 2
# Me llamo Bond, James Bond.
# 5
# Voy a hacerle una oferta que no podrá rechazar
# 3
# Que la fuerza te acompañe
# 6
# Hasta luego, Lucas.

opcion = 0

while opcion != 6:
    print("\n--- MENÚ DE CINE ---")
    print("1. Una cita de Forrest Gump.")
    print("2. Una cita de James Bond.")
    print("3. Una cita de Star Wars.")
    print("4. Una cita de El Sexto Sentido.")
    print("5. Una cita de El Padrino.")
    print("6. Salir de la aplicación.")
    
    opcion = int(input("Elija una opción: "))
    
    if opcion == 1:
        print(">> Mamá siempre decía: 'La vida es como una caja de bombones'.")
    elif opcion == 2:
        print(">> Me llamo Bond, James Bond.")
    elif opcion == 3:
        print(">> Que la fuerza te acompañe.")
    elif opcion == 4:
        print(">> En ocasiones veo muertos.")
    elif opcion == 5:
        print(">> Voy a hacerle una oferta que no podrá rechazar.")
    elif opcion == 6:
        print(">> Hasta luego, Lucas.")
    else:
        print(">> Opción no válida, intente de nuevo.")