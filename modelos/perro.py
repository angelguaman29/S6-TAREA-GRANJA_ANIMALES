# Clase Perro que hereda de Animal

from modelos.animal import Animal


class Perro(Animal):
    
    def __init__(self, nombre, edad, raza, entrenado=False):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, edad, "Perro")
        
        # Atributos especificos del Perro
        self._raza = raza
        self._entrenado = entrenado
    
    def obtener_raza(self):
        # Retorna la raza del perro
        return self._raza
    
    def esta_entrenado(self):
        # Retorna si el perro esta entrenado
        return self._entrenado
    
    def entrenar(self):
        # Entrena al perro
        self._entrenado = True
        print(f"{self._nombre} ha sido entrenado exitosamente.")
    
    def hacer_sonido(self):
        # El perro hace su sonido especifico
        return "¡Guau guau! Soy un perro y me llamo " + self._nombre
    
    def traer_objeto(self):
        # El perro trae un objeto si esta entrenado
        if self._entrenado:
            return f"{self._nombre} trae el objeto felizmente."
        else:
            return f"{self._nombre} no quiere traer el objeto."
    
    def obtener_informacion_completa(self):
        # Retorna informacion completa del perro
        info = self.obtener_informacion()
        info += f", Raza: {self._raza}, Entrenado: {self._entrenado}"
        return info