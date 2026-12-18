# Programa: Gestion de automoviles utilizando clases y objetos

class Automovil:
    # Constructor de la clase
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    # Metodo para mostrar la informacion del automovil
    def mostrar_informacion(self):
        print("Informacion del automovil:")
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Año:", self.año)

    # Metodo para encender el automovil
    def encender(self):
        print("El automovil", self.marca, self.modelo, "esta encendido.")


# Creacion de dos objetos de la clase Automovil
automovil1 = Automovil("Hyundai", "Tucson", 2023)
automovil2 = Automovil("Kia", "Sportage", 2024)

# Mostrar y utilizar los metodos del primer automovil
print("===== AUTOMOVIL 1 =====")
automovil1.mostrar_informacion()
automovil1.encender()

print()  # Separacion entre los resultados

# Mostrar y utilizar los metodos del segundo automovil
print("===== AUTOMOVIL 2 =====")
automovil2.mostrar_informacion()
automovil2.encender()
