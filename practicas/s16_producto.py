# Una clase es un formato; cada objeto es un formato lleno (sesión 16)
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar(self):
        print(self.nombre, "cuesta $", self.precio)

cafe = Producto("Café", 120)
te = Producto("Té", 95)

cafe.mostrar()
te.mostrar()
