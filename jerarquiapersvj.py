class Personaje:
    def __init__(self, nombre, nivel):
        self.nombre = nombre
        self.nivel = nivel

    def atacar(self):
        print(f"{self.nombre} ataca con poder nivel {self.nivel}!")

class Jugador(Personaje):
    def __init__(self, nombre, nivel, clase):
        super().__init__(nombre, nivel)
        self.clase = clase

    def usarHabilidadEspecial(self):
        print(f"{self.nombre}, el {self.clase}, usa su habilidad especial!")

class Enemigo(Personaje):
    def __init__(self, nombre, nivel, tipo):
        super().__init__(nombre, nivel)
        self.tipo = tipo

    def gritar(self):
        print(f"¡El {self.tipo} {self.nombre} grita ferozmente!")


