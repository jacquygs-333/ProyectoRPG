class Inventario:
    def __init__(self):
        self.items = []
    
    def agregar_item(self, item):
        self.items.append(item)
        print(f"Se ha agregado {item.nombre} al inventario.")
    
    def listar_items(self):
        if not self.items:
            print("El inventario está vacío.")
            return

        for i, item in enumerate(self.items, start=1): # enumerate es para enumerar los items desde el numero 1
            descripcion = getattr(item, "danio", None)
            if descripcion is not None:
                print(f"{i}. {item.nombre} (Daño: {descripcion})")
            else:
                curacion = getattr(item, "curacion", None)
                if curacion is not None:
                    print(f"{i}. {item.nombre} (Curación: {curacion})")
                else:
                    print(f"{i}. {item.nombre}")
    
    def inventario_vacio(self):
        return len(self.items) == 0
    
    def sacar_item(self, numero):
        return self.items.pop(numero - 1) 
            
    
    