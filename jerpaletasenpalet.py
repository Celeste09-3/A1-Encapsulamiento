class Paleta:
    def __init__(self, sabor, precio):
        self.sabor = sabor
        self.precio = precio

    def mostrarInformacion(self):
        print(f"Paleta de {self.sabor} - Precio: ${self.precio}")

    def cambiarPrecio(self, cantidad):
        self.precio += cantidad
        print(f"El nuevo precio de la paleta de {self.sabor}: ${self.precio}")

class PaletaAgua(Paleta):
    def __init__(self, sabor, precio, baseAgua=True):
        super().__init__(sabor, precio)
        self.baseAgua = baseAgua
        self.cambiarPrecio(2)

    def mostrarBaseAgua(self):
        print(f"¿La paleta de {self.sabor} es a base de agua? {'Sí' if self.baseAgua else 'No'}")

class PaletaCrema(Paleta):
    def __init__(self, sabor, precio, cremosa=True):
        super().__init__(sabor, precio)
        self.cremosa = cremosa
        self.cambiarPrecio(6)

    def mostrarTexturaCremosa(self):
        print(f"¿La paleta de {self.sabor} es cremosa? {'Sí' if self.cremosa else 'No'}")

class PaletaEspecial(PaletaCrema):
    def __init__(self, sabor, precio, cremosa=True, relleno="Chocolate"):
        super().__init__(sabor, precio, cremosa)
        self.relleno = relleno

    def mostrarRelleno(self):
        print(f"La paleta de {self.sabor} tiene relleno de {self.relleno}.")

    def aplicarDescuento(self, porcentaje):
        self.precio -= self.precio * (porcentaje/100)
        print(f"El precio con descuent es: ${self.precio:.2f}")

