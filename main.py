# Programa principal que ejecuta el sistema de granja

from servicios.granja import Granja
from modelos.perro import Perro
from modelos.gato import Gato
from modelos.vaca import Vaca


def mostrar_menu():
    # Muestra el menu principal
    print("\n" + "-" * 30)
    print("MENU PRINCIPAL - GESTION DE GRANJA")
    print("-" * 30)
    print("1. Agregar un Perro")
    print("2. Agregar un Gato")
    print("3. Agregar una Vaca")
    print("4. Ver todos los animales")
    print("5. Escuchar sonidos de todos los animales")
    print("6. Ver informacion detallada de un animal")
    print("7. Entrenar un perro")
    print("8. Acariciar un gato")
    print("9. Ordenar una vaca")
    print("10. Salir")
    print("-" * 30)


def agregar_perro(granja):
    # Funcion para agregar un perro
    print("\n--- AGREGAR UN PERRO ---")
    nombre = input("Nombre del perro: ")
    edad = int(input("Edad del perro: "))
    raza = input("Raza del perro: ")
    
    perro = Perro(nombre, edad, raza, entrenado=False)
    granja.agregar_animal(perro)


def agregar_gato(granja):
    # Funcion para agregar un gato
    print("\n--- AGREGAR UN GATO ---")
    nombre = input("Nombre del gato: ")
    edad = int(input("Edad del gato: "))
    color = input("Color del gato: ")
    
    gato = Gato(nombre, edad, color, independiente=True)
    granja.agregar_animal(gato)


def agregar_vaca(granja):
    # Funcion para agregar una vaca
    print("\n--- AGREGAR UNA VACA ---")
    nombre = input("Nombre de la vaca: ")
    edad = int(input("Edad de la vaca: "))
    litros = float(input("Litros de leche diarios: "))
    
    vaca = Vaca(nombre, edad, produce_leche=True, litros_diarios=litros)
    granja.agregar_animal(vaca)


def ver_informacion_detallada(granja):
    # Funcion para ver informacion detallada de un animal
    print("\n--- INFORMACION DETALLADA ---")
    
    if granja.contar_animales() == 0:
        print("No hay animales en la granja.")
        return
    
    animales = granja.obtener_animales()
    print("\nAnimales disponibles:")
    for i, animal in enumerate(animales):
        print(f"{i + 1}. {animal.obtener_nombre()}")
    
    try:
        numero = int(input("\nSeleccione el numero del animal: "))
        if 1 <= numero <= len(animales):
            animal_seleccionado = animales[numero - 1]
            print(f"\n{animal_seleccionado.obtener_informacion_completa()}")
            print(f"Sonido: {animal_seleccionado.hacer_sonido()}")
        else:
            print("Numero invalido.")
    except ValueError:
        print("Por favor ingrese un numero valido.")


def entrenar_perro(granja):
    # Funcion para entrenar un perro
    print("\n--- ENTRENAR UN PERRO ---")
    
    if granja.contar_animales() == 0:
        print("No hay animales en la granja.")
        return
    
    animales = granja.obtener_animales()
    print("\nAnimales disponibles:")
    for i, animal in enumerate(animales):
        print(f"{i + 1}. {animal.obtener_nombre()}")
    
    try:
        numero = int(input("\nSeleccione el numero del animal: "))
        if 1 <= numero <= len(animales):
            animal_seleccionado = animales[numero - 1]
            
            if isinstance(animal_seleccionado, Perro):
                animal_seleccionado.entrenar()
                print(animal_seleccionado.traer_objeto())
            else:
                print("Este no es un perro.")
        else:
            print("Numero invalido.")
    except ValueError:
        print("Por favor ingrese un numero valido.")


def acariciar_gato(granja):
    # Funcion para acariciar un gato
    print("\n--- ACARICIAR UN GATO ---")
    
    if granja.contar_animales() == 0:
        print("No hay animales en la granja.")
        return
    
    animales = granja.obtener_animales()
    print("\nAnimales disponibles:")
    for i, animal in enumerate(animales):
        print(f"{i + 1}. {animal.obtener_nombre()}")
    
    try:
        numero = int(input("\nSeleccione el numero del animal: "))
        if 1 <= numero <= len(animales):
            animal_seleccionado = animales[numero - 1]
            
            if isinstance(animal_seleccionado, Gato):
                print(animal_seleccionado.acariciar())
            else:
                print("Este no es un gato.")
        else:
            print("Numero invalido.")
    except ValueError:
        print("Por favor ingrese un numero valido.")


def ordenar_vaca(granja):
    # Funcion para ordenar una vaca
    print("\n--- ORDENAR UNA VACA ---")
    
    if granja.contar_animales() == 0:
        print("No hay animales en la granja.")
        return
    
    animales = granja.obtener_animales()
    print("\nAnimales disponibles:")
    for i, animal in enumerate(animales):
        print(f"{i + 1}. {animal.obtener_nombre()}")
    
    try:
        numero = int(input("\nSeleccione el numero del animal: "))
        if 1 <= numero <= len(animales):
            animal_seleccionado = animales[numero - 1]
            
            if isinstance(animal_seleccionado, Vaca):
                print(animal_seleccionado.ordenar())
            else:
                print("Este no es una vaca.")
        else:
            print("Numero invalido.")
    except ValueError:
        print("Por favor ingrese un numero valido.")


def main():
    # Funcion principal que ejecuta el programa
    print("=" * 70)
    print("SISTEMA DE GESTION DE GRANJA")
    print("Conceptos de POO: Herencia, Encapsulacion y Polimorfismo")
    print("=" * 70)
    
    # Crear la granja
    granja_principal = Granja("La Granja del Campesino")
    
    # Agregar algunos animales iniciales
    print("\nAgregando animales iniciales...")
    granja_principal.agregar_animal(Perro("Rex", 5, "Labrador", entrenado=True))
    granja_principal.agregar_animal(Gato("Michi", 3, "Blanco", independiente=False))
    granja_principal.agregar_animal(Vaca("Bessie", 7, produce_leche=True, litros_diarios=25.0))
    
    # Bucle principal del programa
    programa_activo = True
    
    while programa_activo:
        mostrar_menu()
        
        opcion_usuario = input("Seleccione una opcion: ")
        
        if opcion_usuario == "1":
            agregar_perro(granja_principal)
        
        elif opcion_usuario == "2":
            agregar_gato(granja_principal)
        
        elif opcion_usuario == "3":
            agregar_vaca(granja_principal)
        
        elif opcion_usuario == "4":
            granja_principal.listar_todos_los_animales()
        
        elif opcion_usuario == "5":
            granja_principal.mostrar_sonidos_todos()
        
        elif opcion_usuario == "6":
            ver_informacion_detallada(granja_principal)
        
        elif opcion_usuario == "7":
            entrenar_perro(granja_principal)
        
        elif opcion_usuario == "8":
            acariciar_gato(granja_principal)
        
        elif opcion_usuario == "9":
            ordenar_vaca(granja_principal)
        
        elif opcion_usuario == "10":
            print("\nGracias por usar el sistema de gestion de granja. ")
            programa_activo = False
        
        else:
            print("\nOpcion no valida.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()