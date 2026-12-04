class Combate:
    def __init__(self, jugador, enemigo):
        self.jugador = jugador
        self.enemigo = enemigo
        
    def usar_objeto(self):
        inventario = self.jugador.inventario
        if inventario.inventario_vacio():
            print("No tienes objetos")
            return False
        
        inventario.listar_items()
        seleccion = input("Número del objeto: ")
        if not seleccion.isdigit() or not 1 <= int(seleccion) <= len(inventario.items):
            print("No hay tienes objetos")
            return False
        
        objeto = inventario.sacar_item(int(seleccion))
        objeto.usar(self.jugador)
        return True

    def turno_jugador(self):
        while True:
            print(f"\nTurno de {self.jugador.nombre}")
            print(f"Vida: {self.jugador.consultar_salud()}/{self.jugador.vida_maxima}")
            print("1. Atacar")
            print("2. Usar objeto")
            print("3. Habilidad especial")
            opcion = input("Elige una opción: ")

            if opcion == "1":
                danio = self.jugador.atacar(self.jugador.arma)
                self.enemigo.recibir_danio(danio)
                return
            elif opcion == "2":
                if self.jugador.inventario.esta_vacio():
                    print("No tienes objetos para usar.")
                    continue
                self.jugador.inventario.listar_items()
                numero = int(input("Número del objeto: "))
                objeto = self.jugador.inventario.sacar_item(numero)
                objeto.usar(self.jugador)
                return
            elif opcion == "3":
                self.enemigo.recibir_danio(self.jugador.habilidad())
                return  
            else:
                print("Opción inválida")

    def turno_enemigo(self):
        print(f"\nTurno de {self.enemigo.nombre}")
        daño = self.enemigo.atacar(self.enemigo.arma)
        self.jugador.recibir_danio(daño)

    def iniciar(self):
        print(f"\n¡{self.jugador.nombre} contra {self.enemigo.nombre}!")
        while self.jugador.esta_vivo() and self.enemigo.esta_vivo():
            self.turno_jugador()
            if self.enemigo.esta_vivo():
                self.turno_enemigo()

        if self.jugador.esta_vivo():
            print(f"\n¡{self.jugador.nombre} gana!")
        else:
            print(f"\n{self.jugador.nombre} ha caído...")
        return self.jugador.esta_vivo()