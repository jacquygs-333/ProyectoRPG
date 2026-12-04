from personaje import Personaje

class Guerrero(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, 120, arma)
    
    def habilidad(self):
        print(f"{self.nombre} usa su habilidad especial: Golpe de Guerrero!")
        return self.arma.danio + 10

class Mago(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, 80, arma)
        self.mana = 30
    
    def habilidad(self):
        if self.mana < 10:
            print(f"{self.nombre} no tiene suficiente mana para usar su habilidad especial. Ataque normal en su lugar.")
            return self.atacar
        self.mana -= 10
        print(f"{self.nombre} usa su habilidad especial: Bola de Fuego! {self.mana}")
        return 25
    