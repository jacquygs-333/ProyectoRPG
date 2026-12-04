from arma import Arma
from objeto import Objeto
from personaje import Personaje
from combate import Combate
from heroes import Guerrero, Mago

print("Elige personaje:")
print("1. Guerrero (20 de vida)")
print("2. Mago (80 de vida, Bolda de Fuego)")
eleccion = input("Opción: ")

if eleccion == "1":
    heroe = Guerrero("Bjorn", Arma("Espada de hierro", 30))
else:
    heroe = Mago("Merlin", Arma("Bastón de madera", 80))
    
heroe.inventario.agregar_item(Objeto("Poción pequeña", 20))
heroe.inventario.agregar_item(Objeto("Poción mediana", 40))

Golem = Personaje('Golem', 50, Arma("Navaja", 10))

Combate(heroe, Golem).iniciar()


