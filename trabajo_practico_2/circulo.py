import math

# Ejercicio N°5
class Circulo():

    pi: float = math.pi

    def __init__(self, radio: float):
        self.radio = radio
    
    def establecerRadio(self, radio: float):
        self.radio = radio
    
    def obtenerRadio(self):
        return self.radio
    
    def obtenerDiametro(self):
        return 2 * self.radio
    
    def obtenerArea(self):
        return Circulo.pi * (self.radio**2)
    
    def obtenerPerimetro(self):
        return 2 * Circulo.pi * self.radio
