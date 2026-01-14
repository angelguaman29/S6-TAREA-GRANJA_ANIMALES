# Clase Vaca que hereda de Animal

from modelos.animal import Animal


class Vaca(Animal):
    
    def __init__(self, nombre, edad, produce_leche=True, litros_diarios=20.5):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, edad, "Vaca")
        
        # Atributos especificos de la Vaca
        self._produce_leche = produce_leche
        self._litros_leche_diarios = litros_diarios
    
    def produce_leche(self):
        # Retorna si la vaca produce leche
        return self._produce_leche
    
    def obtener_litros_diarios(self):
        # Retorna los litros de leche diarios
        return self._litros_leche_diarios
    
    def ordenar(self):
        # Ordena la vaca para sacar leche
        if self._produce_leche:
            leche = self._litros_leche_diarios
            return f"Se ordenaron {leche} litros de leche de {self._nombre}"
        else:
            return f"{self._nombre} no produce leche."
    
    def hacer_sonido(self):
        # La vaca hace su sonido especifico
        return "¡Muuu! Soy una vaca y me llamo " + self._nombre
    
    def comer_pasto(self):
        # La vaca come pasto
        return f"{self._nombre} esta pasto en el campo."
    
    def obtener_informacion_completa(self):
        # Retorna informacion completa de la vaca
        info = self.obtener_informacion()
        info += f", Produce Leche: {self._produce_leche}, Litros Diarios: {self._litros_leche_diarios}"
        return info