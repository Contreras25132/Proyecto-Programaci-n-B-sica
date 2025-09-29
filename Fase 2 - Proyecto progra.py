#Universidad Del Valle De Guatemala
#Algoritmos y Programación Básica
#Katherine Contreras, José Eduardo Montiel, Jeremy Harewood
#Fase 2 - Prototipado

# Lista en donde se almacenan actividades
actividades = []

def mostrar_menu():
    print("--- PLANIFICADOR DE ACTIVIDADES ---")
    print("1. Agregar actividad")
    print("2. Mostrar actividades")
    print("3. Eliminar actividad")
    print("4. Temporizador Pomodoro")
    print("5. Salir")

def agregar_actividad():
    actividad = input("Ingresa la actividad (tarea, clase o examen): ")
    fecha = input("Ingresa la fecha (dd/mm/aaaa): ")
    actividades.append(actividad + " - " + fecha)
    print("Tu actividad ha sido agregada correctamente.")

def mostrar_actividades():
    if len(actividades) == 0:
        print("No tienes actividades registradas.")
    else:
        print("Lista de actividades:")
        for i in range(len(actividades)):
            print(f"{i+1}. {actividades[i]}")

def eliminar_actividad():
    mostrar_actividades()
    if len(actividades) > 0:
        opcion = int(input("Ingresa el número de la actividad a eliminar: "))
        if opcion >= 1 and opcion <= len(actividades):
            actividades.pop(opcion-1)
            print("La actividad ha sido eliminada correctamente.")
        else:
            print("Opción inválida.")

def temporizador_pomodoro(periodo):
    j = 0
    while j != periodo:
        print("Inicia termporizador de estudio...")
        for i in range(1, 26): 
            print(f"Minuto {i} de estudio...")
        print("¡El tiempo ha terminado! Tómate un descanso.")
        print("Inicia tu descanso...")
        for i in range(1, 6): 
            print(f"Minuto {i} de descanso...")
        print("¡El tiempo de descanso ha terminado!")
        j+= 1 

# Programa principal
opcion = 0
while opcion != 5:
    mostrar_menu()
    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        agregar_actividad()
    elif opcion == 2:
        mostrar_actividades()
    elif opcion == 3:
        eliminar_actividad()
    elif opcion == 4:
        tiempo = int(input("cuantas horas deseas estudiar, recuerda que los periodos son de 25 minutos:" ))
        periodo = int((tiempo*60)/25)
        temporizador_pomodoro(periodo)
    elif opcion == 5:
        print("Saliendo del programa. ¡Éxitos en tus estudios!")
    else:
        print("Opción inválida, intenta de nuevo.")
