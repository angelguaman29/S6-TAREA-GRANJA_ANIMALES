# Clase Gato que hereda de Animal

from modelos.animal import Animal


class Gato(Animal):
    
    def __init__(self, nombre, edad, color, independiente=True):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, edad, "Gato")
        
        # Atributos especificos del Gato
        self._color = color
        self._independiente = independiente
    
    def obtener_color(self):
        # Retorna el color del gato
        return self._color
    
    def es_independiente(self):
        # Retorna si el gato es independiente
        return self._independiente
    
    def acariciar(self):
        # Acaricia al gato segun su caracter
        if self._independiente:
            return f"{self._nombre} se aleja, prefiere estar solo."
        else:
            return f"{self._nombre} ronronea felizmente."
    
    def hacer_sonido(self):
        # El gato hace su sonido especifico
        return "¡Miau miau! Soy un gato y me llamo " + self._nombre
    
    def rasgunar(self):
        # El gato rasguña los muebles
        return f"{self._nombre} esta rasguñando los muebles."
    
    def obtener_informacion_completa(self):
        # Retorna informacion completa del gato
        info = self.obtener_informacion()
        info += f", Color: {self._color}, Independiente: {self._independiente}"
        return info