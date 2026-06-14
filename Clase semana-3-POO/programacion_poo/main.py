from Mascota import Mascota

# Crear dos objetos
mascota1 = Mascota("Rex", "Perro", 5)
mascota2 = Mascota("Mishi", "Gato", 3)

# Mostrar datos
print("--- Mascota 1 ---")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n--- Mascota 2 ---")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()