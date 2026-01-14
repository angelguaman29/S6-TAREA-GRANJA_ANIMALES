# Clase base que todos los animales van a heredar

class Animal:
    
    def __init__(self, nombre, edad, tipo):
        # Atributos privados del animal
        self._nombre = nombre
        self._edad = edad
        self._tipo = tipo
    
    def obtener_nombre(self):
        # Retorna el nombre del animal
        return self._nombre
    
    def obtener_edad(self):
        # Retorna la edad del animal
        return self._edad
    
    def obtener_tipo(self):
        # Retorna el tipo de animal
        return self._tipo
    
    def establecer_edad(self, nueva_edad):
        # Cambia la edad del animal
        if nueva_edad >= 0:
            self._edad = nueva_edad
    
    def hacer_sonido(self):
        # Metodo que sera reemplazado en cada clase hija
        return "El animal hace un sonido"
    
    def obtener_informacion(self):
        # Retorna informacion basica del animal
        return f"Nombre: {self._nombre}, Tipo: {self._tipo}, Edad: {self._edad} anos"
    
    def mostrar_informacion(self):
        # Imprime la informacion del animal
        print(self.obtener_informacion())