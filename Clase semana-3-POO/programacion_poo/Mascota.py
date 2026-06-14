# Clase Mascota
class Mascota:
    # Constructor con atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar información
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    # Método para hacer sonido
    def hacer_sonido(self):
        print(f"{self.nombre} hace su sonido")