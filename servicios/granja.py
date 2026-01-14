# Clase Granja que gestiona todos los animales

from modelos.animal import Animal
from modelos.perro import Perro
from modelos.gato import Gato
from modelos.vaca import Vaca


class Granja:
    
    def __init__(self, nombre):
        # Nombre de la granja
        self._nombre_granja = nombre
        
        # Lista que almacena los animales
        self._lista_animales = []
    
    def obtener_nombre(self):
        # Retorna el nombre de la granja
        return self._nombre_granja
    
    def agregar_animal(self, animal):
        # Agrega un animal a la granja
        if isinstance(animal, Animal):
            self._lista_animales.append(animal)
            print(f"Se agrego {animal.obtener_nombre()} a la granja.")
        else:
            print("Error: Solo se pueden agregar objetos de tipo Animal.")
    
    def obtener_animales(self):
        # Retorna la lista de animales
        return self._lista_animales
    
    def contar_animales(self):
        # Retorna la cantidad de animales en la granja
        return len(self._lista_animales)
    
    def hacer_sonar_todos(self):
        # Hace que todos los animales hagan su sonido
        sonidos = []
        
        for animal in self._lista_animales:
            # Cada animal hace su propio sonido
            sonido = animal.hacer_sonido()
            sonidos.append(sonido)
        
        return sonidos
    
    def listar_todos_los_animales(self):
        # Muestra informacion de todos los animales
        if self.contar_animales() == 0:
            print("\nLa granja no tiene animales.")
            return
        
        print("\n" + "=" * 30)
        print(f"ANIMALES EN LA GRANJA: {self._nombre_granja}")
        print("=" * 30)
        
        numero = 1
        
        for animal in self._lista_animales:
            print(f"\n{numero}. {animal.obtener_informacion()}")
            
            if hasattr(animal, 'obtener_informacion_completa'):
                print(f"   {animal.obtener_informacion_completa()}")
            
            numero += 1
        
        print("\n" + "=" * 30)
    
    def mostrar_sonidos_todos(self):
        # Muestra los sonidos de todos los animales
        print("\n" + "=" * 30)
        print("SONIDOS DE TODOS LOS ANIMALES")
        print("=" * 30)
        
        sonidos = self.hacer_sonar_todos()
        
        if len(sonidos) == 0:
            print("No hay animales en la granja.")
        else:
            for sonido in sonidos:
                print(f"  {sonido}")
        
        print("=" * 30)