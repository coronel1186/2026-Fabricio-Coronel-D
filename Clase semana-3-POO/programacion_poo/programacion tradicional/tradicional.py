# Función para registrar datos
def registrar():
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = input("Edad: ")
    return nombre, especie, edad

# Función para mostrar datos
def mostrar(nombre, especie, edad):
    print("\n--- Datos Mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)

# Ejecutar
print("=== Sistema Tradicional ===")
n, e, ed = registrar()
mostrar(n, e, ed)